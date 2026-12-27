---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 3
  name: Amazon Device Farm Agentic Access
  operation_count: 77
  slug: amazon-device-farm-agentic-access
  summary_line: 77 operations · 43 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://devicefarm.amazonaws.com
  baseurl_source: declared
  description: The AWS Device Farm API from Amazon Device Farm — 77 operation(s) for aws device farm.
  name: Amazon Device Farm AWS Device Farm API
  phrasing_intents:
  - id: CreateDevicePool
    intent: Create a device pool
    question: How do I group devices into a pool for testing?
  - id: DeleteDevicePool
    intent: Delete a device pool
    question: How do I remove a device pool I no longer need?
  - id: GetDevicePool
    intent: Get a device pool
    question: What rules and max devices does a device pool have?
  - id: ListDevicePools
    intent: List a project's device pools
    question: Which device pools exist in my project?
  - id: UpdateDevicePool
    intent: Update a device pool
    question: How do I change the rules of an existing device pool?
  - id: CreateInstanceProfile
    intent: Create an instance profile
    question: How do I create a profile for private fleet device instances?
  - id: DeleteInstanceProfile
    intent: Delete an instance profile
    question: How do I delete an instance profile I created for private devices?
  - id: GetInstanceProfile
    intent: Get an instance profile
    question: What cleanup and reboot settings does an instance profile have?
  phrasing_ops: 77
  slug: amazon-device-farm-aws-device-farm-api
artifact_total: 265
collections:
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createdevicepool-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateInstanceProfile API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createinstanceprofile-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateNetworkProfile API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createnetworkprofile-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateProject API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createproject-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateRemoteAccessSession API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createremoteaccesssession-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateTestGridProject API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createtestgridproject-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateTestGridUrl API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createtestgridurl-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateUpload API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createupload-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateVPCEConfiguration API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-createvpceconfiguration-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteDevicePool API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deletedevicepool-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteInstanceProfile API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deleteinstanceprofile-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteNetworkProfile API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deletenetworkprofile-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteProject API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deleteproject-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteRemoteAccessSession API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deleteremoteaccesssession-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteRun API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deleterun-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteTestGridProject API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deletetestgridproject-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteUpload API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deleteupload-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteVPCEConfiguration API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-deletevpceconfiguration-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetAccountSettings API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getaccountsettings-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetDevice API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getdevice-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetDeviceInstance API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getdeviceinstance-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetDevicePool API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getdevicepool-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetDevicePoolCompatibility API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getdevicepoolcompatibility-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetInstanceProfile API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getinstanceprofile-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetJob API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getjob-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetNetworkProfile API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getnetworkprofile-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetOfferingStatus API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getofferingstatus-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetProject API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getproject-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetRemoteAccessSession API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getremoteaccesssession-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetRun API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getrun-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetSuite API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getsuite-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetTest API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-gettest-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetTestGridProject API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-gettestgridproject-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetTestGridSession API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-gettestgridsession-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetUpload API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getupload-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetVPCEConfiguration API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-getvpceconfiguration-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.InstallToRemoteAccessSession API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-installtoremoteaccesssession-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListArtifacts API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listartifacts-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListDeviceInstances API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listdeviceinstances-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListDevicePools API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listdevicepools-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListDevices API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listdevices-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListInstanceProfiles API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listinstanceprofiles-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListJobs API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listjobs-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListNetworkProfiles API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listnetworkprofiles-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListOfferingPromotions API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listofferingpromotions-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListOfferings API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listofferings-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListOfferingTransactions API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listofferingtransactions-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListProjects API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listprojects-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListRemoteAccessSessions API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listremoteaccesssessions-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListRuns API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listruns-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListSamples API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listsamples-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListSuites API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listsuites-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTagsForResource API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listtagsforresource-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTestGridProjects API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listtestgridprojects-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTestGridSessionActions API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listtestgridsessionactions-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTestGridSessionArtifacts API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listtestgridsessionartifacts-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTestGridSessions API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listtestgridsessions-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTests API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listtests-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListUniqueProblems API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listuniqueproblems-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListUploads API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listuploads-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListVPCEConfigurations API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-listvpceconfigurations-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.PurchaseOffering API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-purchaseoffering-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.RenewOffering API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-renewoffering-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ScheduleRun API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-schedulerun-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.StopJob API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-stopjob-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.StopRemoteAccessSession API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-stopremoteaccesssession-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.StopRun API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-stoprun-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.TagResource API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-tagresource-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UntagResource API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-untagresource-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateDeviceInstance API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-updatedeviceinstance-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateDevicePool API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-updatedevicepool-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateInstanceProfile API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-updateinstanceprofile-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateNetworkProfile API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-updatenetworkprofile-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateProject API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-updateproject-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateTestGridProject API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-updatetestgridproject-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateUpload API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-updateupload-api
- collection_type: postman
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateVPCEConfiguration API'
  slug: postman-amazon-device-farm-x-amz-target-devicefarm-20150623-updatevpceconfiguration-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createdevicepool-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateInstanceProfile API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createinstanceprofile-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateNetworkProfile API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createnetworkprofile-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateProject API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createproject-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateRemoteAccessSession API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createremoteaccesssession-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateTestGridProject API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createtestgridproject-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateTestGridUrl API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createtestgridurl-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateUpload API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createupload-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateVPCEConfiguration API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-createvpceconfiguration-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteDevicePool API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deletedevicepool-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteInstanceProfile API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deleteinstanceprofile-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteNetworkProfile API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deletenetworkprofile-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteProject API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deleteproject-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteRemoteAccessSession API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deleteremoteaccesssession-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteRun API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deleterun-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteTestGridProject API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deletetestgridproject-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteUpload API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deleteupload-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.DeleteVPCEConfiguration API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-deletevpceconfiguration-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetAccountSettings API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getaccountsettings-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetDevice API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getdevice-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetDeviceInstance API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getdeviceinstance-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetDevicePool API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getdevicepool-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetDevicePoolCompatibility API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getdevicepoolcompatibility-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetInstanceProfile API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getinstanceprofile-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetJob API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getjob-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetNetworkProfile API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getnetworkprofile-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetOfferingStatus API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getofferingstatus-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetProject API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getproject-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetRemoteAccessSession API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getremoteaccesssession-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetRun API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getrun-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetSuite API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getsuite-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetTest API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-gettest-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetTestGridProject API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-gettestgridproject-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetTestGridSession API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-gettestgridsession-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetUpload API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getupload-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.GetVPCEConfiguration API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-getvpceconfiguration-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.InstallToRemoteAccessSession API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-installtoremoteaccesssession-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListArtifacts API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listartifacts-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListDeviceInstances API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listdeviceinstances-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListDevicePools API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listdevicepools-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListDevices API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listdevices-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListInstanceProfiles API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listinstanceprofiles-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListJobs API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listjobs-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListNetworkProfiles API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listnetworkprofiles-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListOfferingPromotions API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listofferingpromotions-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListOfferings API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listofferings-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListOfferingTransactions API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listofferingtransactions-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListProjects API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listprojects-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListRemoteAccessSessions API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listremoteaccesssessions-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListRuns API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listruns-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListSamples API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listsamples-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListSuites API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listsuites-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTagsForResource API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listtagsforresource-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTestGridProjects API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listtestgridprojects-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTestGridSessionActions API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listtestgridsessionactions-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTestGridSessionArtifacts API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listtestgridsessionartifacts-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTestGridSessions API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listtestgridsessions-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListTests API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listtests-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListUniqueProblems API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listuniqueproblems-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListUploads API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listuploads-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ListVPCEConfigurations API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-listvpceconfigurations-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.PurchaseOffering API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-purchaseoffering-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.RenewOffering API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-renewoffering-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.ScheduleRun API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-schedulerun-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.StopJob API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-stopjob-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.StopRemoteAccessSession API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-stopremoteaccesssession-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.StopRun API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-stoprun-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.TagResource API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-tagresource-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UntagResource API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-untagresource-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateDeviceInstance API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-updatedeviceinstance-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateDevicePool API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-updatedevicepool-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateInstanceProfile API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-updateinstanceprofile-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateNetworkProfile API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-updatenetworkprofile-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateProject API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-updateproject-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateTestGridProject API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-updatetestgridproject-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateUpload API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-updateupload-api
- collection_type: open
  name: 'AWS Device Farm #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.CreateDevicePool #X Amz Target=DeviceFarm 20150623.UpdateVPCEConfiguration API'
  slug: open-amazon-device-farm-x-amz-target-devicefarm-20150623-updatevpceconfiguration-api
common:
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/rules/amazon-device-farm-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-device-farm-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/rules/amazon-device-farm-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-device-farm-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/rules/amazon-device-farm-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-device-farm-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/vocabulary/amazon-device-farm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-device-farm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/data-model/amazon-device-farm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-device-farm-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/errors/amazon-device-farm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-device-farm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/conformance/amazon-device-farm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-device-farm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-device-farm/llms/amazon-device-farm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-device-farm-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-device-farm/well-known/amazon-device-farm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-device-farm-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-device-farm/well-known/amazon-device-farm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-device-farm-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-device-farm/hosts/amazon-device-farm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-device-farm-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-device-farm/vendors/amazon-device-farm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-device-farm-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-device-farm/packages/amazon-device-farm-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-device-farm-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-device-farm/packages/amazon-device-farm-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-device-farm-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://aws.amazon.com/security/?nc2=h_dsc_aa_sec
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/AmazonRDS/latest/gettingstartedguide/what-is-rds
- group: commercial
  href: https://artifacts.apis.io/amazon-device-farm/plans/amazon-device-farm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-device-farm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-device-farm/rate-limits/amazon-device-farm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-device-farm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-device-farm/finops/amazon-device-farm-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-device-farm-finops.yml
- group: other
  href: https://artifacts.apis.io/amazon-device-farm/capabilities/amazon-device-farm-capability-edges.yml
  title: Amazon Device Farm Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-device-farm-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-device-farm/overview
- group: agent
  href: https://artifacts.apis.io/amazon-device-farm/agentic-access/amazon-device-farm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-device-farm-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-device-farm/security/amazon-device-farm-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-device-farm-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-device-farm/security/amazon-device-farm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-device-farm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-device-farm/security/amazon-device-farm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-device-farm-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-device-farm/authentication/amazon-device-farm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-device-farm-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/device-farm/
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/device-farm/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/devicefarm/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aws.amazon.com/service-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aws.amazon.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/premiumsupport/
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/mobile/category/mobile-services/aws-device-farm/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/devicefarm/
- group: start
  title: ''
  type: Signup
  url: https://portal.aws.amazon.com/billing/signup
- group: start
  title: ''
  type: Login
  url: https://signin.aws.amazon.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: operate
  title: ''
  type: Contact
  url: https://aws.amazon.com/contact-us/
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/rules/amazon-device-farm-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-device-farm-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-device-farm/vocabulary/amazon-device-farm-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-device-farm-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-device-farm/terms/amazon-device-farm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-device-farm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-device-farm/compliance/amazon-device-farm-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-device-farm-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-device-farm/ai-preferences/amazon-device-farm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-device-farm-ai-preferences.yml
created: '2026-03-16'
description: AWS Device Farm is an application testing service that lets you improve the quality of your web and mobile apps by testing them across an extensive range of desktop browsers and real mobile devices without having to provision and manage any testing infrastructure.
examples:
- key_count: 8
  name: Amazon Device Farm Account Settings Example
  slug: amazon-device-farm-account-settings-example
- key_count: 5
  name: Amazon Device Farm Artifact Example
  slug: amazon-device-farm-artifact-example
- key_count: 21
  name: Amazon Device Farm Device Example
  slug: amazon-device-farm-device-example
- key_count: 3
  name: Amazon Device Farm Device Filter Example
  slug: amazon-device-farm-device-filter-example
- key_count: 6
  name: Amazon Device Farm Device Instance Example
  slug: amazon-device-farm-device-instance-example
- key_count: 6
  name: Amazon Device Farm Device Pool Example
  slug: amazon-device-farm-device-pool-example
- key_count: 2
  name: Amazon Device Farm Incompatibility Message Example
  slug: amazon-device-farm-incompatibility-message-example
- key_count: 6
  name: Amazon Device Farm Instance Profile Example
  slug: amazon-device-farm-instance-profile-example
- key_count: 15
  name: Amazon Device Farm Job Example
  slug: amazon-device-farm-job-example
- key_count: 12
  name: Amazon Device Farm Network Profile Example
  slug: amazon-device-farm-network-profile-example
- key_count: 5
  name: Amazon Device Farm Offering Example
  slug: amazon-device-farm-offering-example
- key_count: 5
  name: Amazon Device Farm Offering Transaction Example
  slug: amazon-device-farm-offering-transaction-example
- key_count: 7
  name: Amazon Device Farm Problem Example
  slug: amazon-device-farm-problem-example
- key_count: 5
  name: Amazon Device Farm Project Example
  slug: amazon-device-farm-project-example
- key_count: 22
  name: Amazon Device Farm Remote Access Session Example
  slug: amazon-device-farm-remote-access-session-example
- key_count: 3
  name: Amazon Device Farm Rule Example
  slug: amazon-device-farm-rule-example
- key_count: 32
  name: Amazon Device Farm Run Example
  slug: amazon-device-farm-run-example
- key_count: 3
  name: Amazon Device Farm Sample Example
  slug: amazon-device-farm-sample-example
- key_count: 11
  name: Amazon Device Farm Suite Example
  slug: amazon-device-farm-suite-example
- key_count: 11
  name: Amazon Device Farm Test Example
  slug: amazon-device-farm-test-example
- key_count: 5
  name: Amazon Device Farm Test Grid Project Example
  slug: amazon-device-farm-test-grid-project-example
- key_count: 5
  name: Amazon Device Farm Test Grid Session Action Example
  slug: amazon-device-farm-test-grid-session-action-example
- key_count: 3
  name: Amazon Device Farm Test Grid Session Artifact Example
  slug: amazon-device-farm-test-grid-session-artifact-example
- key_count: 6
  name: Amazon Device Farm Test Grid Session Example
  slug: amazon-device-farm-test-grid-session-example
- key_count: 10
  name: Amazon Device Farm Upload Example
  slug: amazon-device-farm-upload-example
- key_count: 5
  name: Amazon Device Farm Vpce Configuration Example
  slug: amazon-device-farm-vpce-configuration-example
features:
- description: Test mobile apps on thousands of real physical Android and iOS devices without managing any device infrastructure.
  name: Real Device Testing
- description: Test web applications on desktop browsers using Selenium RemoteWebDriver through Device Farm's test grid.
  name: Desktop Browser Testing
- description: Supports popular test frameworks including Appium, XCTest, Espresso, Calabash, and built-in fuzz testing.
  name: Automated Test Frameworks
- description: Interactively access real devices via remote desktop to manually test and debug your app.
  name: Remote Access Sessions
- description: Simulate different network conditions including bandwidth, latency, and packet loss using network profiles.
  name: Network Condition Simulation
- description: Provision and manage private dedicated devices for exclusive use in testing your applications.
  name: Private Device Fleet
- description: Test apps hosted in private VPCs using VPC endpoint configurations without exposing them publicly.
  name: VPC Integration
- description: Run tests in parallel across multiple devices simultaneously to reduce overall testing time.
  name: Parallel Test Execution
finops:
- has_sources: true
  method: derived
  name: Amazon Device Farm Finops
  primary_unit: device minute
  service_category: ''
  slug: amazon-device-farm-finops
  template: false
image: https://a0.awsstatic.com/libra-css/images/logos/aws_logo_smile_1200x630.png
integrations:
- description: Integrate Device Farm tests as a stage in your CodePipeline CI/CD pipelines for automated testing.
  name: AWS CodePipeline
- description: Trigger Device Farm test runs from CodeBuild projects as part of build and deploy workflows.
  name: AWS CodeBuild
- description: Run Device Farm tests from Jenkins CI using the AWS Device Farm plugin for Jenkins.
  name: Jenkins
- description: Supports Appium test scripts for both Android and iOS cross-platform mobile testing.
  name: Appium
- description: Integrates with Selenium RemoteWebDriver for automated desktop browser testing.
  name: Selenium
- description: Trigger Device Farm test runs using the AWS Device Farm GitHub Action in your workflows.
  name: GitHub Actions
json_schemas:
- name: AccountSettings
  property_count: 8
  slug: amazon-device-farm-account-settings
- name: Artifact
  property_count: 5
  slug: amazon-device-farm-artifact
- name: DeviceFilter
  property_count: 3
  slug: amazon-device-farm-device-filter
- name: DeviceInstance
  property_count: 6
  slug: amazon-device-farm-device-instance
- name: DevicePool
  property_count: 6
  slug: amazon-device-farm-device-pool
- name: Device
  property_count: 21
  slug: amazon-device-farm-device
- name: IncompatibilityMessage
  property_count: 2
  slug: amazon-device-farm-incompatibility-message
- name: InstanceProfile
  property_count: 6
  slug: amazon-device-farm-instance-profile
- name: Job
  property_count: 15
  slug: amazon-device-farm-job
- name: NetworkProfile
  property_count: 12
  slug: amazon-device-farm-network-profile
- name: Offering
  property_count: 5
  slug: amazon-device-farm-offering
- name: OfferingTransaction
  property_count: 5
  slug: amazon-device-farm-offering-transaction
- name: Problem
  property_count: 7
  slug: amazon-device-farm-problem
- name: Project
  property_count: 5
  slug: amazon-device-farm-project
- name: RemoteAccessSession
  property_count: 22
  slug: amazon-device-farm-remote-access-session
- name: Rule
  property_count: 3
  slug: amazon-device-farm-rule
- name: Run
  property_count: 32
  slug: amazon-device-farm-run
- name: Sample
  property_count: 3
  slug: amazon-device-farm-sample
- name: Suite
  property_count: 11
  slug: amazon-device-farm-suite
- name: TestGridProject
  property_count: 5
  slug: amazon-device-farm-test-grid-project
- name: TestGridSessionAction
  property_count: 5
  slug: amazon-device-farm-test-grid-session-action
- name: TestGridSessionArtifact
  property_count: 3
  slug: amazon-device-farm-test-grid-session-artifact
- name: TestGridSession
  property_count: 6
  slug: amazon-device-farm-test-grid-session
- name: Test
  property_count: 11
  slug: amazon-device-farm-test
- name: Upload
  property_count: 10
  slug: amazon-device-farm-upload
- name: VPCEConfiguration
  property_count: 5
  slug: amazon-device-farm-vpce-configuration
json_structures:
- name: Amazon Device Farm Account Settings Structure
  property_count: 8
  slug: amazon-device-farm-account-settings-structure
- name: Amazon Device Farm Artifact Structure
  property_count: 5
  slug: amazon-device-farm-artifact-structure
- name: Amazon Device Farm Device Filter Structure
  property_count: 3
  slug: amazon-device-farm-device-filter-structure
- name: Amazon Device Farm Device Instance Structure
  property_count: 6
  slug: amazon-device-farm-device-instance-structure
- name: Amazon Device Farm Device Pool Structure
  property_count: 6
  slug: amazon-device-farm-device-pool-structure
- name: Amazon Device Farm Device Structure
  property_count: 21
  slug: amazon-device-farm-device-structure
- name: Amazon Device Farm Incompatibility Message Structure
  property_count: 2
  slug: amazon-device-farm-incompatibility-message-structure
- name: Amazon Device Farm Instance Profile Structure
  property_count: 6
  slug: amazon-device-farm-instance-profile-structure
- name: Amazon Device Farm Job Structure
  property_count: 15
  slug: amazon-device-farm-job-structure
- name: Amazon Device Farm Network Profile Structure
  property_count: 12
  slug: amazon-device-farm-network-profile-structure
- name: Amazon Device Farm Offering Structure
  property_count: 5
  slug: amazon-device-farm-offering-structure
- name: Amazon Device Farm Offering Transaction Structure
  property_count: 5
  slug: amazon-device-farm-offering-transaction-structure
- name: Amazon Device Farm Problem Structure
  property_count: 7
  slug: amazon-device-farm-problem-structure
- name: Amazon Device Farm Project Structure
  property_count: 5
  slug: amazon-device-farm-project-structure
- name: Amazon Device Farm Remote Access Session Structure
  property_count: 22
  slug: amazon-device-farm-remote-access-session-structure
- name: Amazon Device Farm Rule Structure
  property_count: 3
  slug: amazon-device-farm-rule-structure
- name: Amazon Device Farm Run Structure
  property_count: 32
  slug: amazon-device-farm-run-structure
- name: Amazon Device Farm Sample Structure
  property_count: 3
  slug: amazon-device-farm-sample-structure
- name: Amazon Device Farm Suite Structure
  property_count: 11
  slug: amazon-device-farm-suite-structure
- name: Amazon Device Farm Test Grid Project Structure
  property_count: 5
  slug: amazon-device-farm-test-grid-project-structure
- name: Amazon Device Farm Test Grid Session Action Structure
  property_count: 5
  slug: amazon-device-farm-test-grid-session-action-structure
- name: Amazon Device Farm Test Grid Session Artifact Structure
  property_count: 3
  slug: amazon-device-farm-test-grid-session-artifact-structure
- name: Amazon Device Farm Test Grid Session Structure
  property_count: 6
  slug: amazon-device-farm-test-grid-session-structure
- name: Amazon Device Farm Test Structure
  property_count: 11
  slug: amazon-device-farm-test-structure
- name: Amazon Device Farm Upload Structure
  property_count: 10
  slug: amazon-device-farm-upload-structure
- name: Amazon Device Farm Vpce Configuration Structure
  property_count: 5
  slug: amazon-device-farm-vpce-configuration-structure
jsonld:
- class_count: 29
  name: Amazon Device Farm Context
  property_count: 115
  slug: amazon-device-farm-context
layout: provider
modified: '2026-05-19'
name: Amazon Device Farm
nav: Providers
network: true
overview: 'Amazon Device Farm is listed with 1 API on the [APIs.io](https://apis.io/) network: AWS Device Farm API. Tagged areas include Application Testing, Amazon Web Services, Device Testing, Mobile Testing, and Quality Assurance.


  The Amazon Device Farm catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Device Farm''s developer surface includes getting-started guide, authentication, developer portal, documentation, support, engineering blog, developer console, and 40 more developer resources.'
plans:
- name: Amazon Device Farm Plans Pricing
  plan_count: 4
  slug: amazon-device-farm-plans-pricing
- name: Amazon Device Farm Price Estimates
  plan_count: 0
  slug: amazon-device-farm-price-estimates
random_paper: 22
rate_limits:
- limit_count: 5
  name: Amazon Device Farm Rate Limits
  slug: amazon-device-farm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Device Farm — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-device-farm-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Amazon Device Farm API Rules
  rule_count: 63
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 2
  slug: amazon-device-farm-rules
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Amazon Device Farm API Rules
  rule_count: 27
  severity_counts:
    error: 12
    hint: 0
    info: 5
    warn: 10
  slug: amazon-device-farm-spectral-rules
score:
  band: exemplar
  composite: 72.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.66
  coverage:
    artifact_dirs: 41
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 31.8
    contract_quality: 85.6
    developer_ergonomics: 67.0
    discoverability: 85.7
    operational_transparency: 35.7
  previous_composite: 72.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-device-farm/amazon-device-farm-2026-06-20T171633.png
security:
- kind: authentication
  name: Amazon Device Farm Authentication
  slug: amazon-device-farm-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Device Farm Domain Security
  slug: amazon-device-farm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Device Farm Vulnerability Disclosure
  slug: amazon-device-farm-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Device Farm Trust Center
  slug: amazon-device-farm-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
slug: amazon-device-farm
tags:
- Application Testing
- Amazon Web Services
- Device Testing
- Mobile Testing
- Quality Assurance
use_cases:
- description: Validate mobile app functionality, performance, and compatibility across a wide range of real Android and iOS devices.
  name: Mobile App Quality Assurance
- description: Ensure your app behaves correctly on different device manufacturers, screen sizes, OS versions, and hardware configurations.
  name: Cross-Device Compatibility Testing
- description: Run Selenium-based browser tests against your web application across multiple desktop browser environments.
  name: Web Application Browser Testing
- description: Integrate device testing into your continuous integration and deployment pipelines for automated quality gates.
  name: CI/CD Test Integration
- description: Measure app performance metrics including CPU usage, memory consumption, and network activity across different devices.
  name: App Performance Benchmarking
website: https://aws.amazon.com/device-farm/
---
