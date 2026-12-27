---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    agent_skills: documented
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 17
  name: Amazon Control Tower Agentic Access
  operation_count: 28
  slug: amazon-control-tower-agentic-access
  summary_line: 28 operations · 17 acting · 17 human-in-the-loop
api_count: 4
apis:
- baseURL: https://controltower.amazonaws.com
  baseurl_source: declared
  description: Operations for applying and managing baselines on organizational units
  name: Amazon Control Tower Baselines API
  phrasing_intents:
  - id: GetBaselineOperation
    intent: Check an asynchronous baseline operation
    question: Has my baseline enablement or reset finished?
  - id: GetBaseline
    intent: Get a baseline definition
    question: What does a specific baseline contain?
  - id: ListBaselines
    intent: List available baselines
    question: Which baselines are available to apply?
  - id: ResetEnabledBaseline
    intent: Re-enable an enabled baseline
    question: How do I re-apply a baseline to an OU after moving a member account?
  - id: EnableBaseline
    intent: Apply a baseline to a target
    question: How do I apply a baseline to an OU?
  - id: GetEnabledBaseline
    intent: Get an enabled baseline
    question: What parameters and version does an enabled baseline have?
  - id: UpdateEnabledBaseline
    intent: Change an enabled baseline's version or parameters
    question: How do I upgrade an enabled baseline to a newer version?
  - id: DisableBaseline
    intent: Remove a baseline from a target
    question: How do I remove a baseline from an OU?
  phrasing_ops: 9
  slug: amazon-control-tower-baselines-api
- baseURL: https://controltower.amazonaws.com
  baseurl_source: declared
  description: Operations for enabling, disabling, and managing guardrail controls on organizational units
  name: Amazon Control Tower Controls API
  phrasing_intents:
  - id: DisableControl
    intent: Turn off a Control Tower control
    question: How do I turn off a control on an OU so its resources are deleted?
  - id: GetControlOperation
    intent: Check a control enable or disable operation
    question: Has my request to enable or disable a control finished?
  - id: ListControlOperations
    intent: List pending or queued control operations
    question: Which enable or disable control operations are still in progress?
  - id: ResetEnabledControl
    intent: Reset an enabled control
    question: How do I reset a control that failed to enable?
  - id: EnableControl
    intent: Turn on a Control Tower control
    question: How do I activate a control across my organization?
  - id: GetEnabledControl
    intent: Get details of an enabled control
    question: What parameters are configured on an enabled control?
  - id: UpdateEnabledControl
    intent: Change an enabled control's parameters
    question: How do I change the parameters of a control that is already enabled?
  - id: ListEnabledControls
    intent: List controls enabled on an OU
    question: Which controls are enabled on an organizational unit?
  phrasing_ops: 8
  slug: amazon-control-tower-controls-api
- baseURL: https://controltower.amazonaws.com
  baseurl_source: declared
  description: Operations for managing AWS Control Tower landing zones
  name: Amazon Control Tower Landing Zones API
  phrasing_intents:
  - id: GetLandingZoneOperation
    intent: Check a landing zone operation's status
    question: Has my landing zone creation or reset finished?
  - id: ListLandingZoneOperations
    intent: List landing zone operations
    question: Which landing zone operations ran in the last 90 days?
  - id: ResetLandingZone
    intent: Reset a landing zone to its original configuration
    question: How do I reset a landing zone to the manifest's original parameters?
  - id: CreateLandingZone
    intent: Create a landing zone from a manifest
    question: How do I launch a new landing zone from a manifest file?
  - id: GetLandingZone
    intent: Get details of a landing zone
    question: What are the details of a specific landing zone?
  - id: UpdateLandingZone
    intent: Update a landing zone with a new version
    question: How do I update an existing landing zone to a new version?
  - id: DeleteLandingZone
    intent: Decommission a landing zone
    question: How do I decommission a landing zone I no longer use?
  - id: ListLandingZones
    intent: List landing zones in the managed account
    question: Which landing zone is deployed in my managed account?
  phrasing_ops: 8
  slug: amazon-control-tower-landing-zones-api
- baseURL: https://controltower.amazonaws.com
  baseurl_source: declared
  description: Operations for tagging AWS Control Tower resources
  name: Amazon Control Tower Tags API
  phrasing_intents:
  - id: TagResource
    intent: Tag a resource
    question: How do I tag an account or OU in Control Tower?
  - id: UntagResource
    intent: Remove tags from a resource
    question: How do I remove tags from an account or OU?
  - id: ListTagsForResource
    intent: List tags on a resource
    question: Which tags are applied to a Control Tower resource?
  phrasing_ops: 3
  slug: amazon-control-tower-tags-api
arazzos:
- description: Create a landing zone, poll the async operation to completion, then read back the landing zone details.
  name: AWS Control Tower Create Landing Zone and Confirm
  slug: amazon-control-tower-create-landing-zone-workflow
- description: Disable a control on an organizational unit and poll the async operation until it completes.
  name: AWS Control Tower Disable Control and Confirm
  slug: amazon-control-tower-disable-control-workflow
- description: Apply a baseline to a target, poll the async operation to completion, then read back the enabled baseline.
  name: AWS Control Tower Enable Baseline and Confirm
  slug: amazon-control-tower-enable-baseline-workflow
- description: Enable a control on an organizational unit, poll the async operation to completion, then read back the enabled control.
  name: AWS Control Tower Enable Control and Confirm
  slug: amazon-control-tower-enable-control-workflow
- description: Upgrade an enabled baseline to a new version, poll the async operation, then read back its details.
  name: AWS Control Tower Update Enabled Baseline and Confirm
  slug: amazon-control-tower-update-enabled-baseline-workflow
- description: Reconfigure an already enabled control, poll the async operation, then read back the updated control.
  name: AWS Control Tower Update Enabled Control and Confirm
  slug: amazon-control-tower-update-enabled-control-workflow
- description: Update a landing zone's version or manifest, poll the async operation, then read back its details.
  name: AWS Control Tower Update Landing Zone and Confirm
  slug: amazon-control-tower-update-landing-zone-workflow
artifact_total: 185
collections:
- collection_type: postman
  name: AWS Control Tower API
  slug: postman-amazon-control-tower
- collection_type: open
  name: AWS Control Tower Baselines API
  slug: open-amazon-control-tower-baselines-api
- collection_type: open
  name: AWS Control Tower Baselines Controls API
  slug: open-amazon-control-tower-controls-api
- collection_type: open
  name: AWS Control Tower Baselines Landing Zones API
  slug: open-amazon-control-tower-landing-zones-api
- collection_type: open
  name: AWS Control Tower Baselines Tags API
  slug: open-amazon-control-tower-tags-api
- collection_type: open
  name: AWS Control Tower API
  slug: open-amazon-control-tower
common:
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/rules/amazon-control-tower-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-control-tower-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/rules/amazon-control-tower-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-control-tower-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/rules/amazon-control-tower-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-control-tower-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/vocabulary/amazon-control-tower-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-control-tower-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-control-tower/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/data-model/amazon-control-tower-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-control-tower-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/conventions/amazon-control-tower-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-control-tower-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/lifecycle/amazon-control-tower-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-control-tower-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/errors/amazon-control-tower-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-control-tower-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/conformance/amazon-control-tower-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-control-tower-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-control-tower/llms/amazon-control-tower-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-control-tower-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-control-tower/well-known/amazon-control-tower-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-control-tower-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-control-tower/well-known/amazon-control-tower-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-control-tower-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-control-tower/hosts/amazon-control-tower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-control-tower-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-control-tower/vendors/amazon-control-tower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-control-tower-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-control-tower/packages/amazon-control-tower-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-control-tower-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-control-tower/packages/amazon-control-tower-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-control-tower-packages.yml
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
  url: https://developer.amazon.com/frustration-free-setup
- group: commercial
  href: https://artifacts.apis.io/amazon-control-tower/plans/amazon-control-tower-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-control-tower-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-control-tower/rate-limits/amazon-control-tower-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-control-tower-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-control-tower/finops/amazon-control-tower-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-control-tower-finops.yml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/controltower/
- group: agent
  href: https://artifacts.apis.io/amazon-control-tower/agentic-access/amazon-control-tower-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-control-tower-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-control-tower/security/amazon-control-tower-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-control-tower-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/amazon-control-tower/security/amazon-control-tower-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-control-tower-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-control-tower/security/amazon-control-tower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-control-tower-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-control-tower/authentication/amazon-control-tower-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-control-tower-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/amazon-control-tower/overview
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/arazzo/amazon-control-tower-create-landing-zone-workflow.yml
  title: AWS Control Tower Create Landing Zone and Confirm
  type: Arazzo
  url: arazzo/amazon-control-tower-create-landing-zone-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/arazzo/amazon-control-tower-disable-control-workflow.yml
  title: AWS Control Tower Disable Control and Confirm
  type: Arazzo
  url: arazzo/amazon-control-tower-disable-control-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/arazzo/amazon-control-tower-enable-baseline-workflow.yml
  title: AWS Control Tower Enable Baseline and Confirm
  type: Arazzo
  url: arazzo/amazon-control-tower-enable-baseline-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/arazzo/amazon-control-tower-enable-control-workflow.yml
  title: AWS Control Tower Enable Control and Confirm
  type: Arazzo
  url: arazzo/amazon-control-tower-enable-control-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/arazzo/amazon-control-tower-update-enabled-baseline-workflow.yml
  title: AWS Control Tower Update Enabled Baseline and Confirm
  type: Arazzo
  url: arazzo/amazon-control-tower-update-enabled-baseline-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/arazzo/amazon-control-tower-update-enabled-control-workflow.yml
  title: AWS Control Tower Update Enabled Control and Confirm
  type: Arazzo
  url: arazzo/amazon-control-tower-update-enabled-control-workflow.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/arazzo/amazon-control-tower-update-landing-zone-workflow.yml
  title: AWS Control Tower Update Landing Zone and Confirm
  type: Arazzo
  url: arazzo/amazon-control-tower-update-landing-zone-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/controltower/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/controltower/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/controltower/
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
  url: https://aws.amazon.com/blogs/mt/category/management-tools/aws-control-tower/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/controltower/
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
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/controltower/pricing/
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/rules/amazon-control-tower-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-control-tower-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-control-tower/vocabulary/amazon-control-tower-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-control-tower-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://aws.amazon.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/amazon-control-tower/terms/amazon-control-tower-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-control-tower-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-control-tower/privacy/amazon-control-tower-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amazon-control-tower-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amazon-control-tower/compliance/amazon-control-tower-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-control-tower-compliance.yml
- group: other
  href: https://artifacts.apis.io/amazon-control-tower/eligibility/amazon-control-tower-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amazon-control-tower-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amazon-control-tower/ai-preferences/amazon-control-tower-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-control-tower-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-control-tower/data-license/amazon-control-tower-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amazon-control-tower-data-license.yml
created: '2026-03-16'
description: AWS Control Tower provides the easiest way to set up and govern a secure, multi-account AWS environment based on best practices. It establishes a landing zone with pre-configured governance and guardrails, enabling organizations to maintain compliance and manage accounts at scale. With over 750 preconfigured controls, it automates account creation, OU registration, and compliance enforcement across the entire AWS organization.
examples:
- key_count: 3
  name: Baseline Example
  slug: baseline-example
- key_count: 6
  name: Baseline Operation Example
  slug: baseline-operation-example
- key_count: 9
  name: Control Operation Example
  slug: control-operation-example
- key_count: 5
  name: Control Operation Summary Example
  slug: control-operation-summary-example
- key_count: 3
  name: Create Landing Zone Request Example
  slug: create-landing-zone-request-example
- key_count: 2
  name: Create Landing Zone Response Example
  slug: create-landing-zone-response-example
- key_count: 1
  name: Delete Landing Zone Response Example
  slug: delete-landing-zone-response-example
- key_count: 1
  name: Disable Baseline Response Example
  slug: disable-baseline-response-example
- key_count: 1
  name: Disable Control Response Example
  slug: disable-control-response-example
- key_count: 5
  name: Enable Baseline Request Example
  slug: enable-baseline-request-example
- key_count: 2
  name: Enable Baseline Response Example
  slug: enable-baseline-response-example
- key_count: 4
  name: Enable Control Request Example
  slug: enable-control-request-example
- key_count: 2
  name: Enable Control Response Example
  slug: enable-control-response-example
- key_count: 6
  name: Enabled Baseline Example
  slug: enabled-baseline-example
- key_count: 2
  name: Enabled Baseline Parameter Example
  slug: enabled-baseline-parameter-example
- key_count: 4
  name: Enabled Baseline Summary Example
  slug: enabled-baseline-summary-example
- key_count: 6
  name: Enabled Control Example
  slug: enabled-control-example
- key_count: 2
  name: Enabled Control Parameter Example
  slug: enabled-control-parameter-example
- key_count: 4
  name: Enabled Control Summary Example
  slug: enabled-control-summary-example
- key_count: 1
  name: Get Baseline Operation Response Example
  slug: get-baseline-operation-response-example
- key_count: 3
  name: Get Baseline Response Example
  slug: get-baseline-response-example
- key_count: 1
  name: Get Control Operation Response Example
  slug: get-control-operation-response-example
- key_count: 1
  name: Get Enabled Baseline Response Example
  slug: get-enabled-baseline-response-example
- key_count: 1
  name: Get Enabled Control Response Example
  slug: get-enabled-control-response-example
- key_count: 1
  name: Get Landing Zone Operation Response Example
  slug: get-landing-zone-operation-response-example
- key_count: 1
  name: Get Landing Zone Response Example
  slug: get-landing-zone-response-example
- key_count: 6
  name: Landing Zone Example
  slug: landing-zone-example
- key_count: 6
  name: Landing Zone Operation Detail Example
  slug: landing-zone-operation-detail-example
- key_count: 4
  name: Landing Zone Operation Summary Example
  slug: landing-zone-operation-summary-example
- key_count: 1
  name: Landing Zone Summary Example
  slug: landing-zone-summary-example
- key_count: 2
  name: List Baselines Response Example
  slug: list-baselines-response-example
- key_count: 2
  name: List Control Operations Response Example
  slug: list-control-operations-response-example
- key_count: 2
  name: List Enabled Baselines Response Example
  slug: list-enabled-baselines-response-example
- key_count: 2
  name: List Enabled Controls Response Example
  slug: list-enabled-controls-response-example
- key_count: 2
  name: List Landing Zone Operations Response Example
  slug: list-landing-zone-operations-response-example
- key_count: 2
  name: List Landing Zones Response Example
  slug: list-landing-zones-response-example
- key_count: 1
  name: Reset Enabled Baseline Response Example
  slug: reset-enabled-baseline-response-example
- key_count: 1
  name: Reset Enabled Control Response Example
  slug: reset-enabled-control-response-example
- key_count: 1
  name: Reset Landing Zone Response Example
  slug: reset-landing-zone-response-example
- key_count: 1
  name: Update Enabled Baseline Response Example
  slug: update-enabled-baseline-response-example
- key_count: 1
  name: Update Enabled Control Response Example
  slug: update-enabled-control-response-example
- key_count: 3
  name: Update Landing Zone Request Example
  slug: update-landing-zone-request-example
- key_count: 1
  name: Update Landing Zone Response Example
  slug: update-landing-zone-response-example
features:
- description: Create, configure, update, reset, and delete AWS Control Tower landing zones programmatically via API, automating multi-account environment setup.
  name: Landing Zone Management
- description: Over 750 preconfigured controls (guardrails) covering security, operations, and compliance. Enable or disable controls on organizational units via API.
  name: Controls (Guardrails) Library
- description: Apply and manage baselines on organizational units (OUs) to register them with AWS Control Tower and enforce standard configurations programmatically.
  name: Baseline Registration
- description: Automate creation of AWS accounts with built-in governance, policies, and security controls through integration with AWS Organizations.
  name: Multi-Account Governance
- description: Deploy preventive, detective, and proactive controls to enforce compliance standards including CIS, NIST, PCI-DSS, HIPAA, and SOC 2.
  name: Compliance Enforcement
- description: Centralized audit logging to Amazon S3 and AWS CloudTrail integration for full visibility into API calls and governance actions.
  name: Audit and Logging
- description: Seamlessly integrate third-party security, compliance, and ITSM tools at scale to enhance your AWS multi-account environment.
  name: Third-Party Integrations
finops:
- has_sources: true
  method: derived
  name: Amazon Control Tower Finops
  primary_unit: ''
  service_category: ''
  slug: amazon-control-tower-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-control-tower.png
integrations:
- description: Native integration with AWS Organizations for multi-account structure, OU management, and account creation within a Control Tower landing zone.
  name: AWS Organizations
- description: Account Factory integration through AWS Service Catalog for self-service account provisioning with pre-approved configurations.
  name: AWS Service Catalog
- description: All Control Tower API calls are logged to AWS CloudTrail for audit trails, security investigations, and compliance reporting.
  name: AWS CloudTrail
- description: Detective controls are implemented using AWS Config rules to continuously evaluate resource compliance within managed accounts.
  name: AWS Config
- description: Integrate Control Tower findings with AWS Security Hub for centralized security posture management and cross-account visibility.
  name: AWS Security Hub
- description: Launch landing zones and enable controls using CloudFormation templates and resource providers for infrastructure-as-code governance.
  name: AWS CloudFormation
- description: Community-supported Terraform providers for managing Control Tower landing zones, controls, and account factory configurations.
  name: Terraform
json_schemas:
- name: ListTagsForResourceInput
  property_count: 1
  slug: amazon-control-tower-list-tags-for-resource-input
- name: ListTagsForResourceOutput
  property_count: 1
  slug: amazon-control-tower-list-tags-for-resource-output
- name: TagResourceInput
  property_count: 2
  slug: amazon-control-tower-tag-resource-input
- name: TagResourceOutput
  property_count: 0
  slug: amazon-control-tower-tag-resource-output
- name: UntagResourceInput
  property_count: 2
  slug: amazon-control-tower-untag-resource-input
- name: UntagResourceOutput
  property_count: 0
  slug: amazon-control-tower-untag-resource-output
- name: BaselineOperation
  property_count: 6
  slug: baseline-operation
- name: Baseline
  property_count: 3
  slug: baseline
- name: ControlOperation
  property_count: 9
  slug: control-operation
- name: ControlOperationSummary
  property_count: 5
  slug: control-operation-summary
- name: CreateLandingZoneRequest
  property_count: 3
  slug: create-landing-zone-request
- name: CreateLandingZoneResponse
  property_count: 2
  slug: create-landing-zone-response
- name: DeleteLandingZoneResponse
  property_count: 1
  slug: delete-landing-zone-response
- name: DisableBaselineResponse
  property_count: 1
  slug: disable-baseline-response
- name: DisableControlResponse
  property_count: 1
  slug: disable-control-response
- name: EnableBaselineRequest
  property_count: 5
  slug: enable-baseline-request
- name: EnableBaselineResponse
  property_count: 2
  slug: enable-baseline-response
- name: EnableControlRequest
  property_count: 4
  slug: enable-control-request
- name: EnableControlResponse
  property_count: 2
  slug: enable-control-response
- name: EnabledBaselineParameter
  property_count: 2
  slug: enabled-baseline-parameter
- name: EnabledBaseline
  property_count: 6
  slug: enabled-baseline
- name: EnabledBaselineSummary
  property_count: 4
  slug: enabled-baseline-summary
- name: EnabledControlParameter
  property_count: 2
  slug: enabled-control-parameter
- name: EnabledControl
  property_count: 6
  slug: enabled-control
- name: EnabledControlSummary
  property_count: 4
  slug: enabled-control-summary
- name: GetBaselineOperationResponse
  property_count: 1
  slug: get-baseline-operation-response
- name: GetBaselineResponse
  property_count: 3
  slug: get-baseline-response
- name: GetControlOperationResponse
  property_count: 1
  slug: get-control-operation-response
- name: GetEnabledBaselineResponse
  property_count: 1
  slug: get-enabled-baseline-response
- name: GetEnabledControlResponse
  property_count: 1
  slug: get-enabled-control-response
- name: GetLandingZoneOperationResponse
  property_count: 1
  slug: get-landing-zone-operation-response
- name: GetLandingZoneResponse
  property_count: 1
  slug: get-landing-zone-response
- name: LandingZoneOperationDetail
  property_count: 6
  slug: landing-zone-operation-detail
- name: LandingZoneOperationSummary
  property_count: 4
  slug: landing-zone-operation-summary
- name: LandingZone
  property_count: 6
  slug: landing-zone
- name: LandingZoneSummary
  property_count: 1
  slug: landing-zone-summary
- name: ListBaselinesResponse
  property_count: 2
  slug: list-baselines-response
- name: ListControlOperationsResponse
  property_count: 2
  slug: list-control-operations-response
- name: ListEnabledBaselinesResponse
  property_count: 2
  slug: list-enabled-baselines-response
- name: ListEnabledControlsResponse
  property_count: 2
  slug: list-enabled-controls-response
- name: ListLandingZoneOperationsResponse
  property_count: 2
  slug: list-landing-zone-operations-response
- name: ListLandingZonesResponse
  property_count: 2
  slug: list-landing-zones-response
- name: ResetEnabledBaselineResponse
  property_count: 1
  slug: reset-enabled-baseline-response
- name: ResetEnabledControlResponse
  property_count: 1
  slug: reset-enabled-control-response
- name: ResetLandingZoneResponse
  property_count: 1
  slug: reset-landing-zone-response
- name: UpdateEnabledBaselineResponse
  property_count: 1
  slug: update-enabled-baseline-response
- name: UpdateEnabledControlResponse
  property_count: 1
  slug: update-enabled-control-response
- name: UpdateLandingZoneRequest
  property_count: 3
  slug: update-landing-zone-request
- name: UpdateLandingZoneResponse
  property_count: 1
  slug: update-landing-zone-response
json_structures:
- name: Baseline Operation Structure
  property_count: 6
  slug: baseline-operation-structure
- name: Baseline Structure
  property_count: 3
  slug: baseline-structure
- name: Control Operation Structure
  property_count: 9
  slug: control-operation-structure
- name: Control Operation Summary Structure
  property_count: 5
  slug: control-operation-summary-structure
- name: Create Landing Zone Request Structure
  property_count: 3
  slug: create-landing-zone-request-structure
- name: Create Landing Zone Response Structure
  property_count: 2
  slug: create-landing-zone-response-structure
- name: Delete Landing Zone Response Structure
  property_count: 1
  slug: delete-landing-zone-response-structure
- name: Disable Baseline Response Structure
  property_count: 1
  slug: disable-baseline-response-structure
- name: Disable Control Response Structure
  property_count: 1
  slug: disable-control-response-structure
- name: Enable Baseline Request Structure
  property_count: 5
  slug: enable-baseline-request-structure
- name: Enable Baseline Response Structure
  property_count: 2
  slug: enable-baseline-response-structure
- name: Enable Control Request Structure
  property_count: 4
  slug: enable-control-request-structure
- name: Enable Control Response Structure
  property_count: 2
  slug: enable-control-response-structure
- name: Enabled Baseline Parameter Structure
  property_count: 2
  slug: enabled-baseline-parameter-structure
- name: Enabled Baseline Structure
  property_count: 6
  slug: enabled-baseline-structure
- name: Enabled Baseline Summary Structure
  property_count: 4
  slug: enabled-baseline-summary-structure
- name: Enabled Control Parameter Structure
  property_count: 2
  slug: enabled-control-parameter-structure
- name: Enabled Control Structure
  property_count: 6
  slug: enabled-control-structure
- name: Enabled Control Summary Structure
  property_count: 4
  slug: enabled-control-summary-structure
- name: Get Baseline Operation Response Structure
  property_count: 1
  slug: get-baseline-operation-response-structure
- name: Get Baseline Response Structure
  property_count: 3
  slug: get-baseline-response-structure
- name: Get Control Operation Response Structure
  property_count: 1
  slug: get-control-operation-response-structure
- name: Get Enabled Baseline Response Structure
  property_count: 1
  slug: get-enabled-baseline-response-structure
- name: Get Enabled Control Response Structure
  property_count: 1
  slug: get-enabled-control-response-structure
- name: Get Landing Zone Operation Response Structure
  property_count: 1
  slug: get-landing-zone-operation-response-structure
- name: Get Landing Zone Response Structure
  property_count: 1
  slug: get-landing-zone-response-structure
- name: Landing Zone Operation Detail Structure
  property_count: 6
  slug: landing-zone-operation-detail-structure
- name: Landing Zone Operation Summary Structure
  property_count: 4
  slug: landing-zone-operation-summary-structure
- name: Landing Zone Structure
  property_count: 6
  slug: landing-zone-structure
- name: Landing Zone Summary Structure
  property_count: 1
  slug: landing-zone-summary-structure
- name: List Baselines Response Structure
  property_count: 2
  slug: list-baselines-response-structure
- name: List Control Operations Response Structure
  property_count: 2
  slug: list-control-operations-response-structure
- name: List Enabled Baselines Response Structure
  property_count: 2
  slug: list-enabled-baselines-response-structure
- name: List Enabled Controls Response Structure
  property_count: 2
  slug: list-enabled-controls-response-structure
- name: List Landing Zone Operations Response Structure
  property_count: 2
  slug: list-landing-zone-operations-response-structure
- name: List Landing Zones Response Structure
  property_count: 2
  slug: list-landing-zones-response-structure
- name: Reset Enabled Baseline Response Structure
  property_count: 1
  slug: reset-enabled-baseline-response-structure
- name: Reset Enabled Control Response Structure
  property_count: 1
  slug: reset-enabled-control-response-structure
- name: Reset Landing Zone Response Structure
  property_count: 1
  slug: reset-landing-zone-response-structure
- name: Update Enabled Baseline Response Structure
  property_count: 1
  slug: update-enabled-baseline-response-structure
- name: Update Enabled Control Response Structure
  property_count: 1
  slug: update-enabled-control-response-structure
- name: Update Landing Zone Request Structure
  property_count: 3
  slug: update-landing-zone-request-structure
- name: Update Landing Zone Response Structure
  property_count: 1
  slug: update-landing-zone-response-structure
jsonld:
- class_count: 46
  name: Amazon Control Tower Context
  property_count: 36
  slug: amazon-control-tower-context
layout: provider
modified: '2026-09-16'
name: Amazon Control Tower
nav: Providers
network: true
overview: 'Amazon Control Tower is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Baselines API, Controls API, Landing Zones API, and 1 more. Tagged areas include Amazon Web Services, Compliance, Governance, Landing Zone, and Multi-Account.


  The Amazon Control Tower catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Amazon Control Tower''s developer surface includes getting-started guide, authentication, developer portal, documentation, support, engineering blog, developer console, and 54 more developer resources.'
plans:
- name: Amazon Control Tower Plans Pricing
  plan_count: 1
  slug: amazon-control-tower-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Amazon Control Tower Rate Limits
  slug: amazon-control-tower-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon Control Tower — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-control-tower-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Amazon Control Tower API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: amazon-control-tower-rules
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: Amazon Control Tower API Rules
  rule_count: 32
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 14
  slug: amazon-control-tower-spectral-rules
score:
  band: exemplar
  composite: 72.0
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
    base: 69.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.04
  coverage:
    artifact_dirs: 47
    catalog_earned: 80.0
    catalog_earned_first_party: 8.0
    catalog_gap: 35.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 81.5
    developer_ergonomics: 72.7
    discoverability: 91.1
    operational_transparency: 35.7
  previous_composite: 72.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/amazon-control-tower/amazon-control-tower-2026-06-20T171608.png
security:
- kind: authentication
  name: Amazon Control Tower Authentication
  slug: amazon-control-tower-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Amazon Control Tower Domain Security
  slug: amazon-control-tower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Control Tower Vulnerability Disclosure
  slug: amazon-control-tower-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon Control Tower Trust Center
  slug: amazon-control-tower-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 2
skills:
- name: enable-control
  slug: amazon-control-tower-enable-control
  url: https://artifacts.apis.io/amazon-control-tower/skills/amazon-control-tower-enable-control.md
- name: manage-baselines
  slug: amazon-control-tower-manage-baselines
  url: https://artifacts.apis.io/amazon-control-tower/skills/amazon-control-tower-manage-baselines.md
slug: amazon-control-tower
tags:
- Amazon Web Services
- Compliance
- Governance
- Landing Zone
- Multi-Account
- Security
- Control
use_cases:
- description: Quickly set up a secure, well-architected multi-account AWS environment with landing zone configuration completed in under 30 minutes.
  name: Multi-Account Environment Setup
- description: Deploy preconfigured controls to enforce regulatory compliance standards such as PCI-DSS, HIPAA, NIST, and SOC 2 across all accounts.
  name: Compliance Automation
- description: Automate provisioning of new AWS accounts with built-in security policies, IAM roles, and governance configurations using Account Factory.
  name: Account Vending
- description: Programmatically register organizational units with Control Tower baselines and apply targeted controls for department-specific governance.
  name: OU Governance
- description: Continuously monitor compliance posture across all accounts and receive alerts when controls are violated or drift is detected.
  name: Risk and Posture Management
website: https://aws.amazon.com/controltower/
---
