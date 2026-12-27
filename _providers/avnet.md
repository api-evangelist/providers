---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 23
apis:
- description: 'Avnet''s distribution-business API programme, relaunched in June 2025 on a global Azure API Management portal: real-time price and availability (getPriceAndQty), inventory and product information for t'
  name: Avnet API Portal (Procurement APIs)
  slug: avnet-api-portal-procurement-apis
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: ADU Groups API List
  name: Avnet ADU Group API
  phrasing_intents:
  - id: getApiV2AduGroups
    intent: List ADU groups
    question: Which ADU groups exist for over-the-air device updates?
  - id: postApiV2AduGroups
    intent: Create an ADU group
    question: How do I create a new ADU group for device update groups?
  phrasing_ops: 2
  slug: avnet-adugroup-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Attribute Api List
  name: Avnet Attribute API
  phrasing_intents:
  - id: postApiV21TemplateAttribute
    intent: Add a data attribute to a device template
    question: How do I add a new attribute to a device template?
  - id: putApiV21TemplateAttributeByAttributeGuid
    intent: Update a device template attribute (v2.1)
    question: How do I rename an existing attribute in a device template with v2.1?
  - id: deleteApiV21TemplateAttributeByAttributeGuid
    intent: Delete a device template attribute (v2.1)
    question: How do I remove an attribute from a device template with v2.1?
  - id: putApiV21TemplateAttributeByAttributeGuidSequence
    intent: Reorder a device template attribute (v2.1)
    question: How do I change the order of attributes in a device template with v2.1?
  - id: getApiV21TemplateAttributeByDeviceTemplateGuid
    intent: List attributes of a device template (v2.1)
    question: What attributes are defined in a device template according to v2.1?
  - id: getApiV21TemplateAttributeByDeviceTemplateGuidLookup
    intent: Get a lookup of device template attributes (v2.1)
    question: Is there a lookup list of attributes for a device template in v2.1?
  - id: postApiV2TemplateAttribute
    intent: Add an attribute to a device template (v2)
    question: How do I add a new attribute to a device template with the v2 API?
  - id: putApiV2TemplateAttributeByAttributeGuid
    intent: Update a device template attribute (v2)
    question: How do I rename an existing attribute in a device template with v2?
  phrasing_ops: 12
  slug: avnet-attribute-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Auth Api List
  name: Avnet Auth API
  phrasing_intents:
  - id: getApiV21AuthBasicToken
    intent: Generate a basic auth token for login
    question: How do I get a basic authentication token before logging in to IoTConnect?
  - id: postApiV21AuthLogin
    intent: Log in and get an access token
    question: How do I log in to IoTConnect and get an access token for private data?
  - id: postApiV21AuthRefreshToken
    intent: Refresh an expired access token
    question: How do I get a new access token after the old one expired?
  - id: getApiV21AuthVerifyToken
    intent: Verify an access token
    question: Is my current access token still valid?
  - id: postApiV21AuthMLogin
    intent: Log in from a mobile device
    question: How do I log in to IoTConnect from a mobile app?
  - id: postApiV21AuthCognitoLogin
    intent: Log in with Cognito
    question: How do I log in to IoTConnect using Cognito?
  - id: postApiV21AuthCognitoValidateOtp
    intent: Validate a Cognito MFA code
    question: How do I confirm the one-time code from my MFA app?
  - id: postApiV21AuthCognitoChangePassword
    intent: Change a user's login password
    question: How do I change a company user's password in IoT Connect?
  phrasing_ops: 14
  slug: avnet-auth-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Azure Sphere Api List
  name: Avnet Azure Sphere API
  phrasing_intents:
  - id: getApiV2SphereDevicesProducts
    intent: List Azure Sphere products
    question: Which Azure Sphere products are available to my IoT Connect tenant?
  - id: postApiV2SphereDevicesProducts
    intent: Create an Azure Sphere product
    question: How do I register a new Azure Sphere product?
  - id: patchApiV2SphereDevicesProductsByGuid
    intent: Update an Azure Sphere product
    question: Can I rename an existing Azure Sphere product?
  - id: deleteApiV2SphereDevicesProductsByGuid
    intent: Delete an Azure Sphere product
    question: How do I remove an Azure Sphere product?
  - id: getApiV2SphereDevicesProductsByGuid
    intent: Get an Azure Sphere product
    question: What are the details of one Azure Sphere product?
  - id: getApiV2SphereDevicesTenantsByTenantIdPermission
    intent: Check Azure Sphere tenant access
    question: Does my IoT Connect tenant have permission to access an Azure Sphere tenant?
  - id: postApiV2SphereDevicesDevicesSyncDeviceDetail
    intent: Sync device groups and products from Azure Sphere
    question: How do I sync device groups and products from an Azure Sphere tenant?
  phrasing_ops: 7
  slug: avnet-azuresphere-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Certificate Api List
  name: Avnet Certificate API
  phrasing_intents:
  - id: postApiV21Certificate
    intent: Add a device certificate (v2.1)
    question: How do I add a new device certificate to the IoTConnect MQTT broker?
  - id: getApiV21Certificate
    intent: List device certificates (v2.1)
    question: How do I list all device certificates in IoTConnect?
  - id: deleteApiV21CertificateByCertificateGuid
    intent: Delete a device certificate (v2.1)
    question: How do I delete a device certificate from IoTConnect?
  - id: getApiV21CertificateByCertificateGuid
    intent: Get a device certificate (v2.1)
    question: How do I view one device certificate in IoTConnect?
  - id: getApiV21CertificateLookupByAuthType
    intent: List certificates for an auth type (v2.1)
    question: Which device certificates can I use for a given authentication type?
  - id: getApiV21DeviceByDeviceIdSelfSignedCertificate
    intent: Get a device's self-signed certificate (v2.1)
    question: How do I get the self-signed certificate for a device I manage?
  - id: getApiV21CertificateDeviceByUniqueId
    intent: Get a device certificate by unique ID (v2.1)
    question: How do I retrieve the certificate for a device from its unique ID?
  - id: getApiV21DeviceByUniqueIdPlatformByPlatformTypeCertificateBundle
    intent: Get a device certificate bundle (v2.1)
    question: How do I get the certificate bundle for a device on a specific platform?
  phrasing_ops: 25
  slug: avnet-certificate-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: CloudTemplate Api List
  name: Avnet Cloud Template API
  phrasing_intents:
  - id: postApiV21CloudTemplateDevice
    intent: Add a device in the v2.1 API
    question: How do I register a new device with the v2.1 API?
  - id: getApiV21CloudTemplateDevice
    intent: List devices in the v2.1 API
    question: Which devices are registered in my company through the v2.1 API?
  - id: putApiV21CloudTemplateByDeviceGuid
    intent: Update a device in the v2.1 API
    question: How do I rename a device using the v2.1 API?
  - id: getApiV21CloudTemplateDeviceByUniqueId
    intent: Get a device in the v2.1 API
    question: What firmware and last connection info does a v2.1 device have?
  - id: deleteApiV21CloudTemplateDeviceByDeviceGuid
    intent: Delete a device in the v2.1 API
    question: How do I remove a device from the v2.1 API?
  - id: postApiV21CloudTemplateDeviceBulkDelete
    intent: Delete devices in the v2.1 API
    question: How do I bulk delete devices through the v2.1 API?
  - id: getApiV21CloudTemplateDeviceBulkDeleteByBatchGuid
    intent: Check a v2.1 bulk delete batch
    question: Did my v2.1 bulk delete batch succeed?
  - id: getApiV21CloudTemplateDeviceBulkDeleteHistory
    intent: List v2.1 bulk delete history
    question: What v2.1 bulk device deletions have I run?
  phrasing_ops: 22
  slug: avnet-cloudtemplate-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Command Api List
  name: Avnet Command API
  phrasing_intents:
  - id: postApiV21TemplateCommand
    intent: Add a command to a device template
    question: How do I add a new command to a device template?
  - id: putApiV21TemplateCommandByCommandGuid
    intent: Update a command in a device template
    question: How do I rename or change an existing template command?
  - id: deleteApiV21TemplateCommandByCommandGuid
    intent: Delete a command from a device template
    question: How do I remove a command from a device template?
  - id: getApiV21TemplateCommandByDeviceTemplateGuid
    intent: List commands in a device template
    question: What commands are defined in my device template?
  - id: getApiV21TemplateCommandByDeviceTemplateGuidLookup
    intent: Get a command lookup for a device template
    question: Can I get a lookup of commands for a template tag?
  - id: postApiV21TemplateCommandDeviceByDeviceGuidSend
    intent: Run a command on a device
    question: How do I send a command to a device right now?
  - id: postApiV21TemplateCommandSend
    intent: Run a command on many devices
    question: How do I send the same command to every device in an entity?
  - id: postApiV21DeviceCommandByUniqueIdSend
    intent: Run a command on a device by unique ID
    question: How do I send a command to a device using its unique ID?
  phrasing_ops: 41
  slug: avnet-command-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Deployment API List
  name: Avnet Deployment API
  phrasing_intents:
  - id: getApiV2Deployments
    intent: List device update deployments
    question: Which scheduled device update deployments exist?
  - id: postApiV2Deployments
    intent: Schedule a device update deployment
    question: How do I schedule a firmware update for my IoT devices?
  phrasing_ops: 2
  slug: avnet-deployment-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Device Api List
  name: Avnet Device API
  slug: avnet-device-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Device Operation Api List
  name: Avnet Device Operation API
  phrasing_intents:
  - id: getApiV21CompanyByCompanyGuidDeviceOperationByDeviceGuidArchiveData
    intent: List archive telemetry data history (v2.1)
    question: How do I see the archive telemetry data history for a device on v2.1?
  - id: postApiV2CompanyByCompanyGuidDeviceOperationByDeviceGuidArchiveData
    intent: Archive device telemetry data
    question: How do I archive old telemetry data for a device?
  - id: getApiV2CompanyByCompanyGuidDeviceOperationByDeviceGuidArchiveData
    intent: List archive telemetry data history (v2)
    question: How do I see the archive telemetry data history for a device on v2?
  phrasing_ops: 3
  slug: avnet-deviceoperation-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Device update API List
  name: Avnet Device Update API
  phrasing_intents:
  - id: getApiV2DeviceUpdatesDevicesLookup
    intent: Look up devices by unique ID
    question: How do I find a device when I only have its unique ID?
  - id: getApiV2DeviceUpdatesDevices
    intent: List devices with tags
    question: Which devices in my company have a tag assigned?
  - id: getApiV2DeviceUpdates
    intent: List device updates
    question: What device updates are available?
  - id: postApiV2DeviceUpdatesTags
    intent: Tag devices
    question: How do I tag several devices at once?
  - id: postApiV2DeviceUpdatesImportUpdate
    intent: Import a device update
    question: How do I import a firmware manifest as a device update?
  - id: getApiV2DeviceUpdatesImportHistory
    intent: List device update import history
    question: What device update imports have been run?
  phrasing_ops: 6
  slug: avnet-deviceupdate-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Direct Method Api List
  name: Avnet Direct Method API
  phrasing_intents:
  - id: postApiV2TemplateDirectMethod
    intent: Add a direct method to a device template
    question: How do I add a new direct method to an IoT device template?
  - id: putApiV2TemplateDirectMethodByDirectMethodGuid
    intent: Update a direct method on a device template
    question: How do I change the timeout of an existing direct method?
  - id: deleteApiV2TemplateDirectMethodByDirectMethodGuid
    intent: Delete a direct method from a device template
    question: How do I remove a direct method from a device template?
  - id: getApiV2TemplateDirectMethodByDeviceTemplateGuid
    intent: List direct methods on a device template
    question: Which direct methods are available on my device template?
  - id: getApiV2TemplateDirectMethodByDeviceTemplateGuidLookup
    intent: Get a direct method lookup for a device template
    question: Is there a lookup table of direct methods for a device template?
  phrasing_ops: 5
  slug: avnet-directmethod-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Entity Api List
  name: Avnet Entity API
  phrasing_intents:
  - id: postApiV21Entity
    intent: Create an entity (v2.1)
    question: How do I add a new company or location under my parent entity?
  - id: getApiV21Entity
    intent: List entities (v2.1)
    question: Which companies and locations can I manage under my IoTConnect account?
  - id: putApiV21EntityByEntityGuid
    intent: Update an entity (v2.1)
    question: Can I change an existing company's name or address?
  - id: deleteApiV21EntityByEntityGuid
    intent: Delete an entity (v2.1)
    question: How do I delete a company or location I no longer manage?
  - id: getApiV21EntityByEntityGuid
    intent: Get an entity (v2.1)
    question: What are the details of one entity in my account?
  - id: getApiV21EntityLookup
    intent: Look up entities (v2.1)
    question: Which entity GUIDs match a company name in v2.1?
  - id: putApiV21EntityByEntityGuidProperties
    intent: Update an entity's custom properties (v2.1)
    question: Can I set custom property values on an entity?
  - id: deleteApiV21EntityByEntityGuidPropertyByPropertyGuid
    intent: Delete an entity's custom property (v2.1)
    question: How do I remove a custom property value from an entity?
  phrasing_ops: 26
  slug: avnet-entity-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Event Api List
  name: Avnet Event API
  phrasing_intents:
  - id: postApiV21EventSubscriptionSubscribe
    intent: Subscribe to an event
    question: How do I get notified when a device is created or its attribute changes?
  - id: putApiV21EventSubscriptionBySubscriptionGuid
    intent: Update an event subscription
    question: Can I change the delivery method of an existing event subscription?
  - id: getApiV21EventSubscriptionBySubscriptionGuid
    intent: Get an event subscription
    question: What delivery method and severity level does a particular event subscription use?
  - id: deleteApiV21EventSubscriptionBySubscriptionGuidUnSubscribe
    intent: Unsubscribe from an event
    question: How do I stop being notified of a specific event?
  - id: getApiV21EventSubscription
    intent: List my event subscriptions
    question: Which events am I subscribed to?
  - id: getApiV21EventTopics
    intent: List event topics
    question: What event topics exist, like Device or User events?
  - id: getApiV21Event
    intent: List predefined events
    question: What predefined events can I subscribe to?
  - id: getApiV21EventByEventid
    intent: Get a predefined event
    question: What does a specific predefined event subscription describe?
  phrasing_ops: 49
  slug: avnet-event-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: FAQ Api List
  name: Avnet Faq API
  phrasing_intents:
  - id: getApiV21Faq
    intent: List FAQs (v2.1)
    question: How do I get the FAQ list from the v2.1 API?
  - id: postApiV21Faq
    intent: Add an FAQ (v2.1)
    question: How do I add a new FAQ to the v2.1 API?
  - id: putApiV21FaqByFaqGuidSequence
    intent: Reorder an FAQ (v2.1)
    question: How do I change the display order of an FAQ on v2.1?
  - id: deleteApiV21FaqByFaqGuid
    intent: Delete an FAQ (v2.1)
    question: How do I delete a FAQ from the v2.1 API?
  - id: getApiV21FaqByFaqGuid
    intent: Get one FAQ (v2.1)
    question: How do I read a single FAQ by its GUID on v2.1?
  - id: putApiV21FaqByFaqGuid
    intent: Update an FAQ (v2.1)
    question: How do I edit an existing FAQ on the v2.1 API?
  - id: getApiV2Faq
    intent: List FAQs (v2)
    question: How do I get the FAQ list from the v2 API?
  - id: postApiV2Faq
    intent: Add an FAQ (v2)
    question: How do I add a new FAQ to the v2 API?
  phrasing_ops: 12
  slug: avnet-faq-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: File Api List
  name: Avnet File API
  phrasing_intents:
  - id: postApiV21File
    intent: Upload a file to the cloud
    question: How do I upload a device image or firmware file to the cloud?
  - id: putApiV21FileByFileGuid
    intent: Replace a file on the cloud
    question: How do I overwrite an existing file in the cloud?
  - id: deleteApiV21FileByModuleTypeByFileGuid
    intent: Delete a file from the cloud
    question: How do I delete a device image from the cloud?
  - id: getApiV21FileByModuleTypeByFileRefGuid
    intent: Download a file by its reference guid
    question: How do I download a device image using its device guid?
  - id: getApiV21FileByUniqueId
    intent: List device image files for a device
    question: Which device image files are stored for a particular device?
  - id: getApiV21FileDeviceTelemetryByUniqueId
    intent: Get device telemetry files for a device
    question: How do I download telemetry files for a device?
  - id: postApiV21FileBulk
    intent: Upload multiple files at once
    question: Can I upload several device images or firmware files in one request?
  - id: postApiV21FileArtifactFile
    intent: Upload a file through the artifact file endpoint
    question: How do I upload a file using the artifact file endpoint?
  phrasing_ops: 24
  slug: avnet-file-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Firmware Api List
  name: Avnet Firmware API
  phrasing_intents:
  - id: postApiV2Firmware
    intent: Create a firmware image
    question: How do I upload a new firmware image for my devices?
  - id: getApiV2Firmware
    intent: List firmware images
    question: Which firmware images are available for my IoT devices?
  - id: putApiV2FirmwareByFirmwareGuid
    intent: Update a firmware image
    question: How do I rename an existing firmware image?
  - id: getApiV2FirmwareByFirmwareGuid
    intent: Get firmware details
    question: What upgrade details are recorded for a firmware image?
  - id: getApiV2FirmwareLookup
    intent: List device firmware images
    question: What firmware versions are available for IoT devices?
  - id: postApiV2FirmwareValidate
    intent: Validate firmware details
    question: Can I check firmware details before uploading them?
  - id: putApiV2FirmwareByFirmwareGuidDeprecate
    intent: Deprecate a firmware image
    question: How do I retire an old firmware image?
  phrasing_ops: 7
  slug: avnet-firmware-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: FirmwareUpgrade Api List
  name: Avnet Firmware Upgrade API
  phrasing_intents:
  - id: postApiV2FirmwareUpgrade
    intent: Add a firmware software version
    question: How do I add a new firmware software version to a firmware?
  - id: getApiV2FirmwareUpgrade
    intent: List firmware software versions
    question: Which firmware software versions are available for my device firmware?
  - id: putApiV2FirmwareUpgradeByFirmwareUpgradeGuid
    intent: Update a firmware upgrade
    question: Can I change the software version on an existing firmware upgrade?
  - id: deleteApiV2FirmwareUpgradeByFirmwareUpgradeGuid
    intent: Delete a firmware upgrade
    question: How do I remove a firmware software version?
  - id: getApiV2FirmwareUpgradeByFirmwareUpgradeGuid
    intent: Get a firmware upgrade
    question: What software version and description does a specific firmware upgrade have?
  - id: putApiV2FirmwareUpgradeByFirmwareUpgradeGuidPublish
    intent: Publish a firmware upgrade
    question: How do I release a draft firmware upgrade to devices?
  - id: getApiV2FirmwareByFirmwareGuidLookup
    intent: Look up firmware software versions
    question: What software versions exist for a given firmware?
  - id: getApiV2FirmwareUpgradeLookupByFirmwareGuid
    intent: Look up firmware upgrade versions
    question: Which firmware upgrades are available for a firmware?
  phrasing_ops: 8
  slug: avnet-firmwareupgrade-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Group Api List
  name: Avnet Group API
  phrasing_intents:
  - id: getApiV21GroupTypes
    intent: List group types (v2.1)
    question: What group types are available in the v2.1 API?
  - id: postApiV21Group
    intent: Create a group (v2.1)
    question: How do I create a new device or user group in the v2.1 API?
  - id: getApiV21Group
    intent: List device groups
    question: How many devices and users belong to each group?
  - id: putApiV21GroupByGroupGuid
    intent: Rename or update a v2.1 group
    question: How do I rename a v2.1 group?
  - id: deleteApiV21GroupByGroupGuid
    intent: Delete a v2.1 group
    question: How do I delete a v2.1 group?
  - id: getApiV21GroupByGroupGuid
    intent: Get a group (v2.1)
    question: What are the details of one v2.1 group?
  - id: getApiV21GroupLookup
    intent: Look up groups (v2.1)
    question: How do I get a quick lookup list of v2.1 groups?
  - id: postApiV21GroupDevice
    intent: Add devices to a group (v2.1)
    question: How do I add several devices to a v2.1 group at once?
  phrasing_ops: 29
  slug: avnet-group-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: IoTEdge Deployments Api List
  name: Avnet Io T Edge Deployment API
  phrasing_intents:
  - id: postApiV2IotEdgeDeployments
    intent: Create an IoT Edge deployment
    question: How do I deploy a set of modules to an IoT Edge device?
  - id: getApiV2IotEdgeDeployments
    intent: List IoT Edge deployments
    question: Which IoT Edge deployments are configured for my device groups?
  phrasing_ops: 2
  slug: avnet-iotedgedeployment-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Jitp Rule Api List
  name: Avnet Jitp Rule API
  phrasing_intents:
  - id: postApiV21JitpRule
    intent: Add a JITP rule
    question: How do I add a new JITP rule for device certificate matching?
  - id: getApiV21JitpRule
    intent: List JITP certificate rules
    question: Which JITP rules are available for device certificate matching?
  - id: getApiV21JitpRuleByJitpRuleGuid
    intent: Get a JITP rule
    question: What regex and settings does a specific JITP rule have?
  - id: deleteApiV21JitpRuleByJitpRuleGuid
    intent: Delete a JITP rule
    question: How do I remove a JITP rule I no longer need?
  - id: putApiV21JitpRuleByJitpRuleguidUpdateRuleSequence
    intent: Reorder JITP rules
    question: Can I change the order JITP rules are evaluated in?
  - id: putApiV21JitpRuleByJitpRuleRegexguidUpdateRuleRegexSequence
    intent: Reorder regex patterns within a JITP rule
    question: Can I change the order of regex patterns inside a JITP rule?
  - id: getApiV21JitpRuleRegextypeLookup
    intent: List available regex types for JITP rules
    question: What regex types can I use in JITP rules?
  - id: deleteApiV21JitpRuleByJitpRuleGuidByJitpRuleRegexGuid
    intent: Delete a regex pattern from a JITP rule
    question: How do I remove one regex pattern from a JITP rule?
  phrasing_ops: 8
  slug: avnet-jitprule-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Managed Integration Api List
  name: Avnet Managed Integration API
  phrasing_intents:
  - id: getApiV21ManagedIntegrationCheckAssociation
    intent: Check whether a device is managed
    question: Is a given device already associated with a managed integration?
  - id: postApiV21ManagedIntegrationCreateAssociation
    intent: Create a managed integration association
    question: How do I associate a device with a managed integration?
  - id: getApiV21ManagedIntegrationDeviceList
    intent: List devices in a managed integration
    question: Which devices are managed by a given connector type?
  - id: postApiV21ManagedIntegrationSendCommand
    intent: Send a command to a managed device
    question: How do I send a command to a device through a managed integration?
  - id: postApiV21ManagedIntegrationAlexaCommand
    intent: Send an Alexa command to a connector device
    question: Can I send a command to an Alexa-enabled connector device from IOTCONNECT?
  - id: getApiV21ManagedIntegrationCommandHistory
    intent: List command history for a managed integration
    question: What commands have been sent to managed devices?
  phrasing_ops: 6
  slug: avnet-managedintegration-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Master Api List
  name: Avnet Master API
  phrasing_intents:
  - id: getApiV21MasterCountry
    intent: List countries (v2.1)
    question: Which countries are available in the v2.1 master data?
  - id: getApiV21MasterCountryByCountryGuidState
    intent: List states of a country (v2.1)
    question: What states belong to a given country in v2.1?
  - id: getApiV21MasterTimezone
    intent: List time zones (v2.1)
    question: Which time zones are in the v2.1 master data?
  - id: postApiV21MasterConnectionverify
    intent: Verify a database or messaging connection (v2.1)
    question: Can I test a SQL Server, RabbitMQ or Service Bus connection through v2.1?
  - id: getApiV21MasterUiMqtt
    intent: Get UI alert or notification config (v2.1)
    question: What MQTT settings does the v2.1 UI alert configuration use?
  - id: getApiV21MasterUiSignalr
    intent: Get UI alert or notification config for SignalR (v2.1)
    question: What SignalR settings does the v2.1 UI alert configuration use?
  - id: getApiV21MasterLanguage
    intent: List languages (v2.1)
    question: Which languages are in the v2.1 master data?
  - id: getApiV21MasterUiProtocol
    intent: Get UI protocol information (v2.1)
    question: What UI protocol settings does the v2.1 API return?
  phrasing_ops: 26
  slug: avnet-master-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Module Api List
  name: Avnet Module API
  phrasing_intents:
  - id: getApiV2ModuleTypeLookup
    intent: List module types
    question: What module types can I create modules for?
  - id: getApiV2ModuleLookup
    intent: List modules
    question: Which firmware modules are available to push?
  - id: getApiV2ModuleByModuleGuid
    intent: Get a module's details
    question: What file name and version does a specific module have?
  - id: putApiV2ModuleByModuleGuid
    intent: Update a module's file and version
    question: How do I change the file name and version of an existing module?
  - id: deleteApiV2ModuleByModuleGuid
    intent: Delete a module
    question: How do I remove a firmware module I no longer need?
  - id: getApiV2Module
    intent: List modules with filters
    question: Can I search my modules by name and page through them?
  - id: postApiV2Module
    intent: Create a firmware module
    question: How do I add a new firmware module to the IoT hub?
  - id: postApiV2ModulePush
    intent: Push a module to devices
    question: How do I push a firmware module to many devices at once?
  phrasing_ops: 9
  slug: avnet-module-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: OTA Api List
  name: Avnet OTA API
  phrasing_intents:
  - id: postApiV2OtaUpdate
    intent: Send an OTA firmware update
    question: How do I push a new firmware version to a group of devices?
  - id: getApiV2OtaUpdate
    intent: List sent OTA firmware updates
    question: Which devices have received each firmware update I sent?
  - id: getApiV2OtaUpdateByOtaUpdateGuid
    intent: List devices receiving an OTA update
    question: Which devices are targeted by a particular OTA update?
  - id: getApiV2OtaUpdateByOtaUpdateGuidStatusByStatus
    intent: List OTA update devices filtered by status
    question: Which devices in a given OTA update are pending, failed or skipped?
  - id: postApiV2OtaUpdateDeviceUpdateHistory
    intent: Get OTA update history for devices
    question: What firmware updates have been sent to a list of devices?
  - id: getApiV2OtaUpdateDeviceByDeviceGuidRecent
    intent: List recent OTA updates for a device
    question: What firmware updates were sent to one device recently?
  - id: putApiV2OtaUpdateDeviceByDeviceGuidOtaupdateItemByOtaUpdateItemGuidStatusByStatus
    intent: Update an OTA update status by device guid
    question: How do I mark an OTA update as failed for a device using its guid?
  - id: putApiV2OtaUpdateDeviceByUniqueIdOtaupdateItemByOtaUpdateItemGuidStatusByStatus
    intent: Update a device's OTA status by unique id
    question: How do I record a firmware update result for a device identified by its unique id?
  phrasing_ops: 14
  slug: avnet-ota-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Property Api List
  name: Avnet Property API
  phrasing_intents:
  - id: getApiV21PropertyType
    intent: List property types (v2.1)
    question: What property types exist for custom properties in v2.1?
  - id: getApiV21PropertyTypeByPropertyTypeId
    intent: List properties of a property type (v2.1)
    question: What custom properties belong to a given property type in v2.1?
  - id: getApiV21PropertyFieldType
    intent: List field types (v2.1)
    question: Which field types can I use for custom properties in v2.1?
  - id: postApiV21Property
    intent: Create a custom property (v2.1)
    question: How do I create a custom property in v2.1?
  - id: putApiV21PropertyByPropertyGuid
    intent: Update a custom property (v2.1)
    question: How do I rename or change the field type of an existing property in v2.1?
  - id: deleteApiV21PropertyTypeByPropertyTypeIdPropertyByPropertyId
    intent: Delete a custom property (v2.1)
    question: How do I delete a custom property in v2.1?
  - id: getApiV21PropertyTypeByPropertyTypeIdPropertyByPropertyId
    intent: Get a custom property (v2.1)
    question: What are the details of one custom property in v2.1?
  - id: getApiV21PropertyCustomFieldType
    intent: List custom field types (v2.1)
    question: What custom field types are available in v2.1?
  phrasing_ops: 16
  slug: avnet-property-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Role Api List
  name: Avnet Role API
  phrasing_intents:
  - id: postApiV21Role
    intent: Create a role in the v2.1 API
    question: How do I create a new role for company users in the v2.1 API?
  - id: putApiV21RoleByRoleGuid
    intent: Update a v2.1 role
    question: How do I rename a role in the v2.1 API?
  - id: deleteApiV21RoleByRoleGuid
    intent: Delete a v2.1 role
    question: How do I delete a role in the v2.1 API?
  - id: getApiV21RoleByRoleGuid
    intent: Get a v2.1 role
    question: What are the details of a v2.1 role?
  - id: putApiV21RoleByRoleGuidStatus
    intent: Activate or deactivate a v2.1 role
    question: How do I deactivate a role in the v2.1 API?
  - id: getApiV21RoleLookup
    intent: List roles in the v2.1 API
    question: Which roles exist in my company according to the v2.1 API?
  - id: getApiV21RoleRoleUser
    intent: List roles with user counts (v2.1)
    question: How many users hold each role in the v2.1 API?
  - id: postApiV2Role
    intent: Create a role in the v2 API
    question: How do I create a new role for company users in the v2 API?
  phrasing_ops: 14
  slug: avnet-role-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Rule Api List
  name: Avnet Rule API
  phrasing_intents:
  - id: postApiV21Rule
    intent: Create a device rule (v2.1)
    question: How do I create a rule that sends an email when a device telemetry value crosses a threshold?
  - id: getApiV21Rule
    intent: List device rules (v2.1)
    question: How do I list all device rules in the v2.1 API?
  - id: putApiV21RuleByRuleGuid
    intent: Update a device rule (v2.1)
    question: How do I change the condition of an existing v2.1 device rule?
  - id: deleteApiV21RuleByRuleGuid
    intent: Delete a device rule (v2.1)
    question: How do I delete a device rule in the v2.1 API?
  - id: getApiV21RuleByRuleGuid
    intent: Get a device rule (v2.1)
    question: How do I view one device rule's details in the v2.1 API?
  - id: postApiV21RuleVerify
    intent: Verify a device rule condition (v2.1)
    question: How do I check that a device rule condition is valid before creating it?
  - id: putApiV21RuleByRuleGuidStatus
    intent: Activate or deactivate a device rule (v2.1)
    question: How do I turn a device rule on or off in the v2.1 API?
  - id: getApiV21RuleCounters
    intent: Count device rules (v2.1)
    question: How many device rules exist in the v2.1 API?
  phrasing_ops: 20
  slug: avnet-rule-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Setting Api List
  name: Avnet Setting API
  phrasing_intents:
  - id: postApiV21TemplateSetting
    intent: Add a twin property to a device template (v2.1)
    question: How do I add a new twin property to a device template with the v2.1 API?
  - id: putApiV21TemplateSettingBySettingGuid
    intent: Update a twin property on a device template (v2.1)
    question: How do I change an existing twin property on a device template with the v2.1 API?
  - id: deleteApiV21TemplateSettingBySettingGuid
    intent: Delete a shadow
    question: How do I delete a shadow from an IoT device?
  - id: getApiV21TemplateSettingByDeviceTemplateGuid
    intent: List twin properties of a device template (v2.1)
    question: What twin properties are defined on a device template with the v2.1 API?
  - id: getApiV21TemplateSettingByDeviceTemplateGuidLookup
    intent: Look up twin properties of a device template (v2.1)
    question: Which v2.1 template properties have data validation?
  - id: getApiV21DeviceByDeviceGuidTemplateSetting
    intent: List twin properties of a device (v2.1)
    question: What twin properties does a specific device have, per the v2.1 API?
  - id: putApiV21TemplateSettingReadOnlyBySettingGuid
    intent: Make a twin property read-only (v2.1)
    question: How do I make an existing twin property read-only with the v2.1 API?
  - id: getApiV21TemplateSettingByDeviceTemplateGuidDevicesLookup
    intent: List devices using a device template (v2.1)
    question: Which devices use a given device template, per the v2.1 API?
  phrasing_ops: 16
  slug: avnet-setting-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: The Shorten API from Avnet — 1 operation(s) for shorten.
  name: Avnet Shorten API
  phrasing_intents:
  - id: getApiV21Shorten
    intent: Get shortened URLs
    question: How do I get the shortened URLs for my IoT devices?
  phrasing_ops: 1
  slug: avnet-shorten-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Telemetry Module Api List
  name: Avnet Telemetry API
  phrasing_intents:
  - id: getApiV21TelemetryDeviceByDeviceGuid
    intent: List a device's latest sensor values
    question: What are the latest values of all sensors on a device?
  - id: getApiV21TelemetryStompReader
    intent: Get STOMP reader or UI alert info
    question: What does the STOMP reader configuration look like?
  - id: getApiV21TelemetryMqttReader
    intent: Get MQTT reader info (v2.1)
    question: Can I see the v2.1 MQTT reader configuration through the API?
  - id: postApiV21TelemetryTemplate
    intent: List devices under telemetry templates (v2.1)
    question: Which devices belong to a given template on the v2.1 template data endpoint?
  - id: postApiV21TelemetryDeviceLocation
    intent: Get device locations by template
    question: How do I get the longitude and latitude of devices in a template?
  - id: getApiV21TelemetryByUniqueIdMqttReader
    intent: Get MQTT reader info for one device (v2.1)
    question: Can I look up the MQTT reader details for a single device with v2.1?
  - id: getApiV21TelemetryByUniqueIdStompReader
    intent: Get STOMP reader for a device
    question: What STOMP reader settings does a device have?
  - id: getApiV21TelemetryByGatewayByUniqueidMqttReader
    intent: Get MQTT reader for a gateway child
    question: What MQTT reader settings does a device behind a gateway have?
  phrasing_ops: 31
  slug: avnet-telemetry-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Template Api List
  name: Avnet Template API
  phrasing_intents:
  - id: postApiV21DeviceTemplate
    intent: Create a device template (v2.1)
    question: How do I create a new device template for my IoT devices?
  - id: getApiV21DeviceTemplate
    intent: List device templates (v2.1)
    question: Which device templates exist in my company's IoT Connect account?
  - id: postApiV21DeviceTemplateQuick
    intent: Create a device template from JSON (v2.1)
    question: Can I create a device template from a JSON file with the v2.1 API?
  - id: putApiV21DeviceTemplateByTemplateGuid
    intent: Update a device template's name and firmware (v2.1)
    question: Can I change the name or firmware of an existing device template?
  - id: deleteApiV21DeviceTemplateByTemplateGuid
    intent: Delete a device template (v2.1)
    question: How do I delete a device template I no longer use?
  - id: getApiV21DeviceTemplateByDeviceTemplateGuid
    intent: Get a device template's details (v2.1)
    question: What attributes, commands and settings does a device template have?
  - id: getApiV21DeviceTemplateByDeviceTemplateGuidLookup
    intent: Get a device template's JSON lookup (v2.1)
    question: Can I get a device template's attribute, command and setting details as JSON?
  - id: getApiV21DeviceTemplateByDeviceTemplateTagLookup
    intent: List a device template's tags (v2.1)
    question: Which tags are defined on a device template?
  phrasing_ops: 41
  slug: avnet-template-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: User Api List
  name: Avnet User API
  phrasing_intents:
  - id: postApiV21User
    intent: Add a new user
    question: How do I add a new user to my company?
  - id: getApiV21User
    intent: List company users
    question: Who are the users in my company?
  - id: putApiV21UserByUserGuid
    intent: Update a user's details
    question: How do I change a user's role, entity or contact number?
  - id: deleteApiV21UserByUserGuid
    intent: Delete a user
    question: How do I remove a user from my company?
  - id: getApiV21UserByUserGuid
    intent: Get one user's details
    question: What are the details of a specific user?
  - id: putApiV21UserByUserGuidStatus
    intent: Activate or deactivate a user
    question: How do I deactivate a user who left the company?
  - id: getApiV21UserLookup
    intent: Look up users by email
    question: How do I find a user by their email address?
  - id: getApiV21RoleByRoleGuidUser
    intent: List users with a role
    question: Which users hold a particular role?
  phrasing_ops: 62
  slug: avnet-user-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Wireless Device Api List
  name: Avnet Wireless Device API
  phrasing_intents:
  - id: postApiV21WirelessDevice
    intent: Add a wireless IoT device
    question: How do I register a new LoRaWAN or Sidewalk device in IoTConnect?
  - id: postApiV21WirelessDeviceByUniqueId
    intent: Get hex files for a wireless device
    question: How do I download the firmware hex files for a wireless thing?
  - id: postApiV21WirelessDeviceQueuedMessages
    intent: List queued messages for a wireless device
    question: What messages are queued for a wireless device?
  - id: deleteApiV21WirelessDeviceByUniqueIdQueuedMessages
    intent: Clear queued messages from a device
    question: How do I clear all queued messages from a wireless device?
  - id: getApiV21WirelessDeviceByUniqueIdCommandStatus
    intent: Check a wireless device's command status
    question: Has the command I sent to a wireless device been processed?
  - id: postApiV21WirelessDeviceAdvanceLog
    intent: Get wireless device logs
    question: Where can I see the advanced logs for a wireless device?
  - id: getApiV21WirelessDeviceLorawanMasterData
    intent: Get LoRaWAN master data
    question: What LoRaWAN RF regions and MAC versions are supported?
  - id: getApiV21WirelessDeviceLorawanProfileByProfileGuid
    intent: Get a LoRaWAN device profile
    question: What settings does a specific LoRaWAN device profile contain?
  phrasing_ops: 28
  slug: avnet-wirelessdevice-api
- baseURL: https://apigw.avnet.com
  baseurl_source: declared
  description: Data export Api List
  name: Avnet Data Export API
  phrasing_intents:
  - id: postApiV21DataExport
    intent: Export device telemetry data (v2.1)
    question: How do I export a device's telemetry history as a file?
  - id: getApiV21DataExport
    intent: List data export requests (v2.1)
    question: Which data export requests have been made and what is their status?
  - id: postApiV2DataExport
    intent: Export device telemetry data (v2)
    question: How do I export a device's telemetry history through the v2 API?
  - id: getApiV2DataExport
    intent: List data export requests (v2)
    question: What telemetry data export requests exist in the older v2 API?
  - id: postApiV2DataExportChild
    intent: Export child telemetry data (v2)
    question: Can I export telemetry for a device's child nodes?
  phrasing_ops: 5
  slug: avnet-data-export-api
artifact_total: 46
asyncapis:
- description: ''
  name: Avnet Iotconnect Webhooks
  slug: avnet-iotconnect-webhooks
common:
- group: other
  href: https://artifacts.apis.io/avnet/capabilities/avnet-capability-edges.yml
  title: Avnet Business Capability Map
  type: CapabilityMap
  url: capabilities/avnet-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/avnet/overlays/avnet-iotconnect-master-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avnet-iotconnect-master-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avnet/overlays/avnet-iotconnect-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avnet-iotconnect-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avnet/overlays/avnet-iotconnect-user-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avnet-iotconnect-user-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avnet/overlays/avnet-iotconnect-device-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avnet-iotconnect-device-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avnet/overlays/avnet-iotconnect-firmware-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avnet-iotconnect-firmware-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avnet/overlays/avnet-iotconnect-event-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avnet-iotconnect-event-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avnet/overlays/avnet-iotconnect-telemetry-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avnet-iotconnect-telemetry-overlay.yaml
- group: other
  href: https://artifacts.apis.io/avnet/overlays/avnet-iotconnect-file-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/avnet-iotconnect-file-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/avnet/security/avnet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avnet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avnet.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avnet
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avnet/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apiportal.avnet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iotconnect.io/iotconnect/rest-api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.iotconnect.io/iotconnect/rest-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.iotconnect.io/iotconnect/quick-start/
- group: operate
  title: ''
  type: FAQ
  url: https://apiportal.avnet.com/help/FAQ
- group: operate
  title: ''
  type: Support
  url: https://apiportal.avnet.com/help/Support
- group: start
  title: ''
  type: SignUp
  url: https://apiportal.avnet.com/signup
- group: start
  title: ''
  type: Login
  url: https://apiportal.avnet.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://my.avnet.com/emea/about-us/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://my.avnet.com/emea/about-us/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avnet-iotconnect
- group: operate
  title: ''
  type: StatusPage
  url: https://docs.iotconnect.io/iotconnect/platform/health/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.iotconnect.io/iotconnect/platform/product-updates/
- group: auth
  href: https://artifacts.apis.io/avnet/authentication/avnet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avnet-authentication.yml
- group: design
  href: https://artifacts.apis.io/avnet/conventions/avnet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/avnet-conventions.yml
- group: operate
  href: https://artifacts.apis.io/avnet/rate-limits/avnet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/avnet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/avnet/plans/avnet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/avnet-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/avnet/lifecycle/avnet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/avnet-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/avnet/changelog/avnet-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/avnet-changelog.yml
- group: design
  href: https://artifacts.apis.io/avnet/conformance/avnet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/avnet-conformance.yml
- group: design
  href: https://artifacts.apis.io/avnet/errors/avnet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/avnet-problem-types.yml
- group: build
  href: https://artifacts.apis.io/avnet/packages/avnet-packages.yml
  title: ''
  type: Packages
  url: packages/avnet-packages.yml
- group: build
  href: https://artifacts.apis.io/avnet/packages/avnet-packages.yml
  title: ''
  type: SDKs
  url: packages/avnet-packages.yml
- group: build
  href: https://artifacts.apis.io/avnet/cli/avnet-cli.yml
  title: ''
  type: CLI
  url: cli/avnet-cli.yml
- group: agent
  href: https://artifacts.apis.io/avnet/mcp/avnet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/avnet-mcp.yml
- group: design
  href: https://artifacts.apis.io/avnet/asyncapi/avnet-iotconnect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/avnet-iotconnect-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/avnet/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/avnet/llms/avnet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/avnet-llms.txt
- group: design
  href: https://artifacts.apis.io/avnet/data-model/avnet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/avnet-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/avnet/terms/avnet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/avnet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/avnet/privacy/avnet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avnet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/avnet/eligibility/avnet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/avnet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/avnet/ai-preferences/avnet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/avnet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/avnet/data-license/avnet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/avnet-data-license.yml
created: '2026-01-01'
description: 'Avnet is a global technology distributor and solutions provider that delivers electronic components, embedded solutions, and design and supply chain services to industrial and commercial customers. It publishes two API surfaces: the Avnet API Portal (apiportal.avnet.com, launched June 2025) for procurement data such as real-time price and availability across its Avnet, Abacus, Silica and EBV Elektronik trading companies, gated behind per-product subscription approval; and the /IOTCONNECT IoT platform (iotconnect.io), whose eight REST modules — master, authenticate, user, device, firmware, event, telemetry and file — serve live Swagger definitions and ship first-party device and REST SDKs on GitHub and PyPI.'
finops:
- has_sources: true
  method: derived
  name: Avnet Finops
  primary_unit: ''
  service_category: ''
  slug: avnet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avnet.png
layout: provider
mcp_servers:
- description: MCP server; 10 tools listed. A candidate, not confirmed as published by the provider.
  name: Avnet MCP Server
  slug: avnet-mcp-yml
modified: '2026-09-18'
name: Avnet
nav: Providers
network: true
overview: 'Avnet publishes 23 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including ADU Group API, Attribute API, Auth API, and 33 more. Tagged areas include Fortune 500, Electronics, Components, Supply Chain, and IoT.


  The Avnet catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Avnet''s developer surface includes documentation, API reference, getting-started guide, FAQ, support, signup flow, changelog, and 40 more developer resources.'
plans:
- name: Avnet Plans Pricing
  plan_count: 0
  slug: avnet-plans-pricing
press:
- date: ''
  title: News & Press Releases | EBV Elektronik
  url: https://my.avnet.com/ebv/about-us/about-ebv-elektronik/newsroom/press-releases/
- date: ''
  title: EBV Elektronik augments its portfolio of Artificial ...
  url: https://my.avnet.com/wcm/connect/f8cde148-b6cc-465a-a5d1-83091ef9d0f6/EBV+Elektronik+augments+its+portfolio+of+Artificial+Intelligence+solutions+with+highly+innovative+technology+from+Hailo.pdf?MOD=AJPERES&ContentCache=NONE&CACHE=NONE&CVID=oMq7teE
- date: ''
  title: EMBRACING AI | Avnet Insight | Avnet APAC
  url: https://www.avnet.com/apac/resources/research/avnet-insight-2025-embracing-ai/press-release/
- date: ''
  title: 'Avnet Insights: Engineers Get Behind AI'
  url: https://news.avnet.com/press-releases/press-release-details/2025/Avnet-Insights-Engineers-Get-Behind-AI--2025-JtsDEnneAx/default.aspx
- date: ''
  title: Avnet's 5th Annual AI Adoption Research Series ...
  url: https://www.linkedin.com/posts/heather-vana-apr-93704a5_mediarelations-aiadoption-electroniccomponents-activity-7418000006252556288-yHY-
random_paper: 22
rate_limits:
- limit_count: 2
  name: Avnet Rate Limits
  slug: avnet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Avnet API Rules
  rule_count: 55
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 14
  slug: avnet-rules
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.17
  coverage:
    artifact_dirs: 40
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 53.4
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 59.5
  previous_composite: 56.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 35
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/avnet/avnet-2026-07-25T202003.png
security:
- kind: authentication
  name: Avnet Authentication
  slug: avnet-authentication
  summary_line: apiKey/oauth2/http · 4 schemes
- kind: domain-security
  name: Avnet Domain Security
  slug: avnet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: avnet-iotconnect-onboard-device
  slug: avnet-iotconnect-onboard-device
  url: https://artifacts.apis.io/avnet/skills/avnet-iotconnect-onboard-device.md
- name: avnet-iotconnect-ota-update
  slug: avnet-iotconnect-ota-update
  url: https://artifacts.apis.io/avnet/skills/avnet-iotconnect-ota-update.md
slug: avnet
tags:
- Fortune 500
- Electronics
- Components
- Supply Chain
- IoT
- Manufacturing
- Distribution
- Procurement
- Device Management
- Firmware
website: https://www.avnet.com
---
