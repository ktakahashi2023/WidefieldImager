daqs = daq.getDevices;
dq=daq.createSession(daqs(1).Vendor.ID); %object for communication with DAQ - digital lines

addDigitalChannel(dq,daqs(1).ID,'port0/line0:2','InputOnly'); %input channels to trigger data acquisition and control timing of animal behavior (0.2: trial start, 0.3: stim on)
trialtriggers=[];
stimtriggers=[];
stoptriggers=[];

while true
    data = inputSingleScan(dq); %trigger lines
    if data(2)>0
        stimtriggers=[stimtriggers tic];
    end
    if data(1)>0
        trialtriggers=[trialtriggers tic];
    end
    if data(3)>0
        stoptriggers=[stoptriggers tic];
    end
end

figure
plot(diff(stoptriggers))