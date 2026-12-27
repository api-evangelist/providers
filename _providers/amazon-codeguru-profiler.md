---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Amazon CodeGuru Profiler Agentic Access
  operation_count: 23
  slug: amazon-codeguru-profiler-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 3
apis:
- baseURL: https://codeguru-profiler.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Internal API from Amazon CodeGuru Profiler — 4 operation(s) for internal.
  name: Amazon CodeGuru Profiler Internal API
  phrasing_intents:
  - id: GetFindingsReportAccountSummary
    intent: Summarize findings reports across the account
    question: Which of my profiling groups have findings reports across my whole AWS account?
  - id: SubmitFeedback
    intent: Give feedback on a detected anomaly
    question: How do I tell the profiler whether a detected anomaly was useful?
  phrasing_ops: 2
  slug: amazon-codeguru-profiler-internal-api
- baseURL: https://codeguru-profiler.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Tags API from Amazon CodeGuru Profiler — 2 operation(s) for tags.
  name: Amazon CodeGuru Profiler Tags API
  phrasing_intents:
  - id: ListTagsForResource
    intent: List tags on a profiling resource
    question: What tags are currently assigned to my profiling group?
  - id: TagResource
    intent: Add tags to a profiling resource
    question: How do I add cost-allocation tags to an existing profiling group?
  phrasing_ops: 2
  slug: amazon-codeguru-profiler-tags-api
- baseURL: https://codeguru-profiler.us-east-1.amazonaws.com
  baseurl_source: declared
  description: The Profiling Groups API from Amazon CodeGuru Profiler — 13 operation(s) for profiling groups.
  name: Amazon CodeGuru Profiler Profiling Groups API
  phrasing_intents:
  - id: ListProfilingGroups
    intent: List profiling groups
    question: Which profiling groups exist in my account?
  - id: DescribeProfilingGroup
    intent: Get details of one profiling group
    question: What compute platform and profiling status does a particular profiling group have?
  - id: UpdateProfilingGroup
    intent: Turn profiling on or off for a group
    question: How do I pause profiling on an existing profiling group without deleting it?
  - id: DeleteProfilingGroup
    intent: Delete a profiling group
    question: How do I permanently remove a profiling group I no longer use?
  - id: AddNotificationChannels
    intent: Add anomaly notification channels to a group
    question: How do I get alerted when the profiler detects an anomaly in my app?
  - id: GetNotificationConfiguration
    intent: View anomaly notification settings for a group
    question: Where are anomaly alerts for my profiling group currently being sent?
  - id: RemoveNotificationChannel
    intent: Remove an anomaly notification channel
    question: How do I stop anomaly alerts going to one channel for a profiling group?
  - id: BatchGetFrameMetricData
    intent: Get time series data for frame metrics
    question: Can I chart how much time a specific stack frame took over a period?
  phrasing_ops: 12
  slug: amazon-codeguru-profiler-profiling-groups-api
artifact_total: 348
asyncapis:
- description: ''
  name: Amazon Codeguru Profiler Notifications
  slug: amazon-codeguru-profiler-notifications
collections:
- collection_type: open
  name: Amazon CodeGuru Profiler Internal API
  slug: open-amazon-codeguru-profiler-internal-api
- collection_type: open
  name: Amazon CodeGuru Profiler Internal ProfilingGroups API
  slug: open-amazon-codeguru-profiler-profilinggroups-api
- collection_type: open
  name: Amazon CodeGuru Profiler Internal ProfilingGroups#clientToken API
  slug: open-amazon-codeguru-profiler-profilinggroups-clienttoken-api
- collection_type: open
  name: Amazon CodeGuru Profiler Internal Tags API
  slug: open-amazon-codeguru-profiler-tags-api
common:
- group: commercial
  href: https://artifacts.apis.io/amazon-codeguru-profiler/finops/amazon-codeguru-profiler-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-codeguru-profiler-finops.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/rules/amazon-codeguru-profiler-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeguru-profiler-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/rules/amazon-codeguru-profiler-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeguru-profiler-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/rules/amazon-codeguru-profiler-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-codeguru-profiler-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/vocabulary/amazon-codeguru-profiler-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codeguru-profiler-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-profiler/hosts/amazon-codeguru-profiler-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-codeguru-profiler-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-profiler/vendors/amazon-codeguru-profiler-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-codeguru-profiler-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://aws.amazon.com/media/?nc2=h_sol_ind_med
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-profiler/security/amazon-codeguru-profiler-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/amazon-codeguru-profiler-trust-center.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-profiler/capabilities/amazon-codeguru-profiler-capability-edges.yml
  title: Amazon CodeGuru Profiler Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-codeguru-profiler-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-profiler/overlays/amazon-codeguru-profiler-profilinggroups-clienttoken-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-codeguru-profiler-profilinggroups-clienttoken-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-profiler/overlays/amazon-codeguru-profiler-profilinggroups-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-codeguru-profiler-profilinggroups-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://aws.amazon.com/codeguru/profiler/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aws.amazon.com/codeguru/latest/profiler-ug/setting-up.html
- group: commercial
  title: ''
  type: Pricing
  url: https://aws.amazon.com/codeguru/profiler/pricing/
- group: start
  title: ''
  type: Console
  url: https://console.aws.amazon.com/codeguru/profiler
- group: start
  title: ''
  type: Portal
  url: https://aws.amazon.com/codeguru/profiler/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aws.amazon.com/codeguru/latest/profiler-ug/what-is-codeguru-profiler.html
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
  type: StatusPage
  url: https://health.aws.amazon.com/health/status
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/devops/
- group: start
  title: ''
  type: SignUp
  url: https://portal.aws.amazon.com/gp/aws/developer/registration/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aws
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/rules/amazon-codeguru-profiler-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-codeguru-profiler-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/vocabulary/amazon-codeguru-profiler-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-codeguru-profiler-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/json-ld/amazon-codeguru-profiler-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-codeguru-profiler-context.jsonld
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-profiler/mcp/amazon-codeguru-profiler-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/amazon-codeguru-profiler-mcp.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-profiler/overlays/amazon-codeguru-profiler-openapi-original-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/amazon-codeguru-profiler-openapi-original-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-profiler/agentic-access/amazon-codeguru-profiler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-codeguru-profiler-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-profiler/security/amazon-codeguru-profiler-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-codeguru-profiler-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-profiler/security/amazon-codeguru-profiler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-codeguru-profiler-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-profiler/authentication/amazon-codeguru-profiler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-codeguru-profiler-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://aws.amazon.com/blogs/devops/tag/codeguru-profiler/feed/
- group: build
  href: https://artifacts.apis.io/amazon-codeguru-profiler/packages/amazon-codeguru-profiler-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-codeguru-profiler-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-codeguru-profiler/packages/amazon-codeguru-profiler-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-codeguru-profiler-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-codeguru-profiler/cli/amazon-codeguru-profiler-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-codeguru-profiler-cli.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-profiler/well-known/amazon-codeguru-profiler-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-codeguru-profiler-well-known.yml
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-profiler/well-known/amazon-codeguru-profiler-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-codeguru-profiler-security.txt
- group: auth
  href: https://artifacts.apis.io/amazon-codeguru-profiler/security/amazon-codeguru-profiler-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/amazon-codeguru-profiler-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-profiler/llms/amazon-codeguru-profiler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-codeguru-profiler-llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/conformance/amazon-codeguru-profiler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-codeguru-profiler-conformance.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/errors/amazon-codeguru-profiler-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-codeguru-profiler-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/lifecycle/amazon-codeguru-profiler-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amazon-codeguru-profiler-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codeguru-profiler/lifecycle/amazon-codeguru-profiler-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/amazon-codeguru-profiler-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/conventions/amazon-codeguru-profiler-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-codeguru-profiler-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/conventions/amazon-codeguru-profiler-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-codeguru-profiler-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/data-model/amazon-codeguru-profiler-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-codeguru-profiler-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-codeguru-profiler/plans/amazon-codeguru-profiler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-codeguru-profiler-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codeguru-profiler/rate-limits/amazon-codeguru-profiler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-codeguru-profiler-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/amazon-codeguru-profiler/changelog/amazon-codeguru-profiler-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/amazon-codeguru-profiler-changelog.yml
- group: agent
  href: https://artifacts.apis.io/amazon-codeguru-profiler/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/asyncapi/amazon-codeguru-profiler-notifications.yml
  title: ''
  type: Webhooks
  url: asyncapi/amazon-codeguru-profiler-notifications.yml
- group: design
  href: https://artifacts.apis.io/amazon-codeguru-profiler/rules/amazon-codeguru-profiler-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/amazon-codeguru-profiler-jsonschema-spectral-rules.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://aws.amazon.com/codeguru/profiler/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.aws.amazon.com/codeguru/latest/profiler-api/Welcome.html
- group: operate
  title: ''
  type: FAQ
  url: https://aws.amazon.com/codeguru/profiler/faqs/
- group: auth
  title: ''
  type: Compliance
  url: https://aws.amazon.com/compliance/programs/
- group: operate
  title: ''
  type: Support
  url: https://aws.amazon.com/contact-us/
- group: commercial
  href: https://artifacts.apis.io/amazon-codeguru-profiler/terms/amazon-codeguru-profiler-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amazon-codeguru-profiler-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amazon-codeguru-profiler/compliance/amazon-codeguru-profiler-compliance.yml
  title: ''
  type: Attestations
  url: compliance/amazon-codeguru-profiler-compliance.yml
- group: docs
  href: https://artifacts.apis.io/amazon-codeguru-profiler/ai-preferences/amazon-codeguru-profiler-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amazon-codeguru-profiler-ai-preferences.yml
created: '2026-03-16'
description: Amazon CodeGuru Profiler collects runtime performance data from your live applications, providing recommendations to help you reduce CPU utilization, cut costs, and improve application performance. The profiler analyzes your application's CPU and heap usage to identify the most expensive lines of code and offers actionable recommendations.
examples:
- key_count: 1
  name: Amazon CodeGuru Profiler Add Notification Channels Request Example
  slug: amazon-codeguru-profiler-add-notification-channels-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler Add Notification Channels Response Example
  slug: amazon-codeguru-profiler-add-notification-channels-response-example
- key_count: 3
  name: Amazon CodeGuru Profiler Agent Configuration Example
  slug: amazon-codeguru-profiler-agent-configuration-example
- key_count: 1
  name: Amazon CodeGuru Profiler Agent Orchestration Config Example
  slug: amazon-codeguru-profiler-agent-orchestration-config-example
- key_count: 0
  name: Amazon CodeGuru Profiler Agent Parameters Example
  slug: amazon-codeguru-profiler-agent-parameters-example
- key_count: 2
  name: Amazon CodeGuru Profiler Aggregated Profile Time Example
  slug: amazon-codeguru-profiler-aggregated-profile-time-example
- key_count: 3
  name: Amazon CodeGuru Profiler Anomaly Example
  slug: amazon-codeguru-profiler-anomaly-example
- key_count: 4
  name: Amazon CodeGuru Profiler Anomaly Instance Example
  slug: amazon-codeguru-profiler-anomaly-instance-example
- key_count: 1
  name: Amazon CodeGuru Profiler Batch Get Frame Metric Data Request Example
  slug: amazon-codeguru-profiler-batch-get-frame-metric-data-request-example
- key_count: 6
  name: Amazon CodeGuru Profiler Batch Get Frame Metric Data Response Example
  slug: amazon-codeguru-profiler-batch-get-frame-metric-data-response-example
- key_count: 3
  name: Amazon CodeGuru Profiler Channel Example
  slug: amazon-codeguru-profiler-channel-example
- key_count: 2
  name: Amazon CodeGuru Profiler Configure Agent Request Example
  slug: amazon-codeguru-profiler-configure-agent-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler Configure Agent Response Example
  slug: amazon-codeguru-profiler-configure-agent-response-example
- key_count: 4
  name: Amazon CodeGuru Profiler Create Profiling Group Request Example
  slug: amazon-codeguru-profiler-create-profiling-group-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler Create Profiling Group Response Example
  slug: amazon-codeguru-profiler-create-profiling-group-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler Delete Profiling Group Request Example
  slug: amazon-codeguru-profiler-delete-profiling-group-request-example
- key_count: 0
  name: Amazon CodeGuru Profiler Delete Profiling Group Response Example
  slug: amazon-codeguru-profiler-delete-profiling-group-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler Describe Profiling Group Request Example
  slug: amazon-codeguru-profiler-describe-profiling-group-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler Describe Profiling Group Response Example
  slug: amazon-codeguru-profiler-describe-profiling-group-response-example
- key_count: 5
  name: Amazon CodeGuru Profiler Findings Report Summary Example
  slug: amazon-codeguru-profiler-findings-report-summary-example
- key_count: 2
  name: Amazon CodeGuru Profiler Frame Metric Datum Example
  slug: amazon-codeguru-profiler-frame-metric-datum-example
- key_count: 3
  name: Amazon CodeGuru Profiler Frame Metric Example
  slug: amazon-codeguru-profiler-frame-metric-example
- key_count: 0
  name: Amazon CodeGuru Profiler Get Findings Report Account Summary Request Example
  slug: amazon-codeguru-profiler-get-findings-report-account-summary-request-example
- key_count: 2
  name: Amazon CodeGuru Profiler Get Findings Report Account Summary Response Example
  slug: amazon-codeguru-profiler-get-findings-report-account-summary-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler Get Notification Configuration Request Example
  slug: amazon-codeguru-profiler-get-notification-configuration-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler Get Notification Configuration Response Example
  slug: amazon-codeguru-profiler-get-notification-configuration-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler Get Policy Request Example
  slug: amazon-codeguru-profiler-get-policy-request-example
- key_count: 2
  name: Amazon CodeGuru Profiler Get Policy Response Example
  slug: amazon-codeguru-profiler-get-policy-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler Get Profile Request Example
  slug: amazon-codeguru-profiler-get-profile-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler Get Profile Response Example
  slug: amazon-codeguru-profiler-get-profile-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler Get Recommendations Request Example
  slug: amazon-codeguru-profiler-get-recommendations-request-example
- key_count: 5
  name: Amazon CodeGuru Profiler Get Recommendations Response Example
  slug: amazon-codeguru-profiler-get-recommendations-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler List Findings Reports Request Example
  slug: amazon-codeguru-profiler-list-findings-reports-request-example
- key_count: 2
  name: Amazon CodeGuru Profiler List Findings Reports Response Example
  slug: amazon-codeguru-profiler-list-findings-reports-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler List Profile Times Request Example
  slug: amazon-codeguru-profiler-list-profile-times-request-example
- key_count: 2
  name: Amazon CodeGuru Profiler List Profile Times Response Example
  slug: amazon-codeguru-profiler-list-profile-times-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler List Profiling Groups Request Example
  slug: amazon-codeguru-profiler-list-profiling-groups-request-example
- key_count: 3
  name: Amazon CodeGuru Profiler List Profiling Groups Response Example
  slug: amazon-codeguru-profiler-list-profiling-groups-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler List Tags For Resource Request Example
  slug: amazon-codeguru-profiler-list-tags-for-resource-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler List Tags For Resource Response Example
  slug: amazon-codeguru-profiler-list-tags-for-resource-response-example
- key_count: 3
  name: Amazon CodeGuru Profiler Match Example
  slug: amazon-codeguru-profiler-match-example
- key_count: 0
  name: Amazon CodeGuru Profiler Metadata Example
  slug: amazon-codeguru-profiler-metadata-example
- key_count: 3
  name: Amazon CodeGuru Profiler Metric Example
  slug: amazon-codeguru-profiler-metric-example
- key_count: 1
  name: Amazon CodeGuru Profiler Notification Configuration Example
  slug: amazon-codeguru-profiler-notification-configuration-example
- key_count: 7
  name: Amazon CodeGuru Profiler Pattern Example
  slug: amazon-codeguru-profiler-pattern-example
- key_count: 1
  name: Amazon CodeGuru Profiler Post Agent Profile Request Example
  slug: amazon-codeguru-profiler-post-agent-profile-request-example
- key_count: 0
  name: Amazon CodeGuru Profiler Post Agent Profile Response Example
  slug: amazon-codeguru-profiler-post-agent-profile-response-example
- key_count: 1
  name: Amazon CodeGuru Profiler Profile Time Example
  slug: amazon-codeguru-profiler-profile-time-example
- key_count: 8
  name: Amazon CodeGuru Profiler Profiling Group Description Example
  slug: amazon-codeguru-profiler-profiling-group-description-example
- key_count: 3
  name: Amazon CodeGuru Profiler Profiling Status Example
  slug: amazon-codeguru-profiler-profiling-status-example
- key_count: 2
  name: Amazon CodeGuru Profiler Put Permission Request Example
  slug: amazon-codeguru-profiler-put-permission-request-example
- key_count: 2
  name: Amazon CodeGuru Profiler Put Permission Response Example
  slug: amazon-codeguru-profiler-put-permission-response-example
- key_count: 6
  name: Amazon CodeGuru Profiler Recommendation Example
  slug: amazon-codeguru-profiler-recommendation-example
- key_count: 0
  name: Amazon CodeGuru Profiler Remove Notification Channel Request Example
  slug: amazon-codeguru-profiler-remove-notification-channel-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler Remove Notification Channel Response Example
  slug: amazon-codeguru-profiler-remove-notification-channel-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler Remove Permission Request Example
  slug: amazon-codeguru-profiler-remove-permission-request-example
- key_count: 2
  name: Amazon CodeGuru Profiler Remove Permission Response Example
  slug: amazon-codeguru-profiler-remove-permission-response-example
- key_count: 2
  name: Amazon CodeGuru Profiler Submit Feedback Request Example
  slug: amazon-codeguru-profiler-submit-feedback-request-example
- key_count: 0
  name: Amazon CodeGuru Profiler Submit Feedback Response Example
  slug: amazon-codeguru-profiler-submit-feedback-response-example
- key_count: 1
  name: Amazon CodeGuru Profiler Tag Resource Request Example
  slug: amazon-codeguru-profiler-tag-resource-request-example
- key_count: 0
  name: Amazon CodeGuru Profiler Tag Resource Response Example
  slug: amazon-codeguru-profiler-tag-resource-response-example
- key_count: 0
  name: Amazon CodeGuru Profiler Tags Map Example
  slug: amazon-codeguru-profiler-tags-map-example
- key_count: 1
  name: Amazon CodeGuru Profiler Timestamp Structure Example
  slug: amazon-codeguru-profiler-timestamp-structure-example
- key_count: 0
  name: Amazon CodeGuru Profiler Unprocessed End Time Map Example
  slug: amazon-codeguru-profiler-unprocessed-end-time-map-example
- key_count: 0
  name: Amazon CodeGuru Profiler Untag Resource Request Example
  slug: amazon-codeguru-profiler-untag-resource-request-example
- key_count: 0
  name: Amazon CodeGuru Profiler Untag Resource Response Example
  slug: amazon-codeguru-profiler-untag-resource-response-example
- key_count: 1
  name: Amazon CodeGuru Profiler Update Profiling Group Request Example
  slug: amazon-codeguru-profiler-update-profiling-group-request-example
- key_count: 1
  name: Amazon CodeGuru Profiler Update Profiling Group Response Example
  slug: amazon-codeguru-profiler-update-profiling-group-response-example
- key_count: 1
  name: Amazon CodeGuru Profiler User Feedback Example
  slug: amazon-codeguru-profiler-user-feedback-example
features:
- description: Continuously profile application CPU utilization and heap usage in production without significant overhead.
  name: Application Profiling
- description: Receive actionable recommendations from machine learning models identifying expensive code paths and resource inefficiencies.
  name: AI-Powered Recommendations
- description: Visualize CPU usage with flame graphs that highlight the most resource-intensive code paths.
  name: Flame Graphs
- description: Automatically detect anomalies in application performance and CPU utilization patterns.
  name: Anomaly Detection
- description: Profile JVM-based applications and Python applications using language-specific profiling agents.
  name: Java and Python Support
finops:
- has_sources: true
  method: derived
  name: Amazon CodeGuru Profiler Finops
  primary_unit: sampling hour
  service_category: ''
  slug: amazon-codeguru-profiler-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-codeguru-profiler.png
integrations:
- description: Profile Lambda function execution to identify performance bottlenecks.
  name: AWS Lambda
- description: Profile containerized applications running on ECS.
  name: Amazon ECS
- description: Profile applications running on EC2 instances.
  name: Amazon EC2
- description: Combine profiling insights with code review recommendations.
  name: AWS CodeGuru Reviewer
json_schemas:
- name: ActionGroup
  property_count: 0
  slug: amazon-codeguru-profiler-action-group
- name: AddNotificationChannelsRequest
  property_count: 1
  slug: amazon-codeguru-profiler-add-notification-channels-request
- name: AddNotificationChannelsResponse
  property_count: 1
  slug: amazon-codeguru-profiler-add-notification-channels-response
- name: AgentConfiguration
  property_count: 3
  slug: amazon-codeguru-profiler-agent-configuration
- name: AgentOrchestrationConfig
  property_count: 1
  slug: amazon-codeguru-profiler-agent-orchestration-config
- name: AgentParameterField
  property_count: 0
  slug: amazon-codeguru-profiler-agent-parameter-field
- name: AgentParameters
  property_count: 0
  slug: amazon-codeguru-profiler-agent-parameters
- name: AgentProfile
  property_count: 0
  slug: amazon-codeguru-profiler-agent-profile
- name: AggregatedProfile
  property_count: 0
  slug: amazon-codeguru-profiler-aggregated-profile
- name: AggregatedProfileTime
  property_count: 2
  slug: amazon-codeguru-profiler-aggregated-profile-time
- name: AggregationPeriod
  property_count: 0
  slug: amazon-codeguru-profiler-aggregation-period
- name: Anomalies
  property_count: 0
  slug: amazon-codeguru-profiler-anomalies
- name: AnomalyInstanceId
  property_count: 0
  slug: amazon-codeguru-profiler-anomaly-instance-id
- name: AnomalyInstance
  property_count: 4
  slug: amazon-codeguru-profiler-anomaly-instance
- name: AnomalyInstances
  property_count: 0
  slug: amazon-codeguru-profiler-anomaly-instances
- name: Anomaly
  property_count: 3
  slug: amazon-codeguru-profiler-anomaly
- name: BatchGetFrameMetricDataRequest
  property_count: 1
  slug: amazon-codeguru-profiler-batch-get-frame-metric-data-request
- name: BatchGetFrameMetricDataResponse
  property_count: 6
  slug: amazon-codeguru-profiler-batch-get-frame-metric-data-response
- name: Boolean
  property_count: 0
  slug: amazon-codeguru-profiler-boolean
- name: ChannelId
  property_count: 0
  slug: amazon-codeguru-profiler-channel-id
- name: Channel
  property_count: 3
  slug: amazon-codeguru-profiler-channel
- name: ChannelUri
  property_count: 0
  slug: amazon-codeguru-profiler-channel-uri
- name: Channels
  property_count: 0
  slug: amazon-codeguru-profiler-channels
- name: ClientToken
  property_count: 0
  slug: amazon-codeguru-profiler-client-token
- name: ComputePlatform
  property_count: 0
  slug: amazon-codeguru-profiler-compute-platform
- name: ConfigureAgentRequest
  property_count: 2
  slug: amazon-codeguru-profiler-configure-agent-request
- name: ConfigureAgentResponse
  property_count: 1
  slug: amazon-codeguru-profiler-configure-agent-response
- name: CreateProfilingGroupRequest
  property_count: 4
  slug: amazon-codeguru-profiler-create-profiling-group-request
- name: CreateProfilingGroupResponse
  property_count: 1
  slug: amazon-codeguru-profiler-create-profiling-group-response
- name: DeleteProfilingGroupRequest
  property_count: 0
  slug: amazon-codeguru-profiler-delete-profiling-group-request
- name: DeleteProfilingGroupResponse
  property_count: 0
  slug: amazon-codeguru-profiler-delete-profiling-group-response
- name: DescribeProfilingGroupRequest
  property_count: 0
  slug: amazon-codeguru-profiler-describe-profiling-group-request
- name: DescribeProfilingGroupResponse
  property_count: 1
  slug: amazon-codeguru-profiler-describe-profiling-group-response
- name: Double
  property_count: 0
  slug: amazon-codeguru-profiler-double
- name: EventPublisher
  property_count: 0
  slug: amazon-codeguru-profiler-event-publisher
- name: EventPublishers
  property_count: 0
  slug: amazon-codeguru-profiler-event-publishers
- name: FeedbackType
  property_count: 0
  slug: amazon-codeguru-profiler-feedback-type
- name: FindingsReportId
  property_count: 0
  slug: amazon-codeguru-profiler-findings-report-id
- name: FindingsReportSummaries
  property_count: 0
  slug: amazon-codeguru-profiler-findings-report-summaries
- name: FindingsReportSummary
  property_count: 5
  slug: amazon-codeguru-profiler-findings-report-summary
- name: FleetInstanceId
  property_count: 0
  slug: amazon-codeguru-profiler-fleet-instance-id
- name: FrameMetricData
  property_count: 0
  slug: amazon-codeguru-profiler-frame-metric-data
- name: FrameMetricDatum
  property_count: 2
  slug: amazon-codeguru-profiler-frame-metric-datum
- name: FrameMetric
  property_count: 3
  slug: amazon-codeguru-profiler-frame-metric
- name: FrameMetricValue
  property_count: 0
  slug: amazon-codeguru-profiler-frame-metric-value
- name: FrameMetricValues
  property_count: 0
  slug: amazon-codeguru-profiler-frame-metric-values
- name: FrameMetrics
  property_count: 0
  slug: amazon-codeguru-profiler-frame-metrics
- name: GetFindingsReportAccountSummaryRequest
  property_count: 0
  slug: amazon-codeguru-profiler-get-findings-report-account-summary-request
- name: GetFindingsReportAccountSummaryResponse
  property_count: 2
  slug: amazon-codeguru-profiler-get-findings-report-account-summary-response
- name: GetNotificationConfigurationRequest
  property_count: 0
  slug: amazon-codeguru-profiler-get-notification-configuration-request
- name: GetNotificationConfigurationResponse
  property_count: 1
  slug: amazon-codeguru-profiler-get-notification-configuration-response
- name: GetPolicyRequest
  property_count: 0
  slug: amazon-codeguru-profiler-get-policy-request
- name: GetPolicyResponse
  property_count: 2
  slug: amazon-codeguru-profiler-get-policy-response
- name: GetProfileRequest
  property_count: 0
  slug: amazon-codeguru-profiler-get-profile-request
- name: GetProfileResponse
  property_count: 1
  slug: amazon-codeguru-profiler-get-profile-response
- name: GetRecommendationsRequest
  property_count: 0
  slug: amazon-codeguru-profiler-get-recommendations-request
- name: GetRecommendationsResponse
  property_count: 5
  slug: amazon-codeguru-profiler-get-recommendations-response
- name: Integer
  property_count: 0
  slug: amazon-codeguru-profiler-integer
- name: ListFindingsReportsRequest
  property_count: 0
  slug: amazon-codeguru-profiler-list-findings-reports-request
- name: ListFindingsReportsResponse
  property_count: 2
  slug: amazon-codeguru-profiler-list-findings-reports-response
- name: ListOfTimestamps
  property_count: 0
  slug: amazon-codeguru-profiler-list-of-timestamps
- name: ListProfileTimesRequest
  property_count: 0
  slug: amazon-codeguru-profiler-list-profile-times-request
- name: ListProfileTimesResponse
  property_count: 2
  slug: amazon-codeguru-profiler-list-profile-times-response
- name: ListProfilingGroupsRequest
  property_count: 0
  slug: amazon-codeguru-profiler-list-profiling-groups-request
- name: ListProfilingGroupsResponse
  property_count: 3
  slug: amazon-codeguru-profiler-list-profiling-groups-response
- name: ListTagsForResourceRequest
  property_count: 0
  slug: amazon-codeguru-profiler-list-tags-for-resource-request
- name: ListTagsForResourceResponse
  property_count: 1
  slug: amazon-codeguru-profiler-list-tags-for-resource-response
- name: Locale
  property_count: 0
  slug: amazon-codeguru-profiler-locale
- name: Match
  property_count: 3
  slug: amazon-codeguru-profiler-match
- name: Matches
  property_count: 0
  slug: amazon-codeguru-profiler-matches
- name: MaxDepth
  property_count: 0
  slug: amazon-codeguru-profiler-max-depth
- name: MaxResults
  property_count: 0
  slug: amazon-codeguru-profiler-max-results
- name: MetadataField
  property_count: 0
  slug: amazon-codeguru-profiler-metadata-field
- name: Metadata
  property_count: 0
  slug: amazon-codeguru-profiler-metadata
- name: Metric
  property_count: 3
  slug: amazon-codeguru-profiler-metric
- name: MetricType
  property_count: 0
  slug: amazon-codeguru-profiler-metric-type
- name: NotificationConfiguration
  property_count: 1
  slug: amazon-codeguru-profiler-notification-configuration
- name: OrderBy
  property_count: 0
  slug: amazon-codeguru-profiler-order-by
- name: PaginationToken
  property_count: 0
  slug: amazon-codeguru-profiler-pagination-token
- name: Pattern
  property_count: 7
  slug: amazon-codeguru-profiler-pattern
- name: Percentage
  property_count: 0
  slug: amazon-codeguru-profiler-percentage
- name: Period
  property_count: 0
  slug: amazon-codeguru-profiler-period
- name: PostAgentProfileRequest
  property_count: 1
  slug: amazon-codeguru-profiler-post-agent-profile-request
- name: PostAgentProfileResponse
  property_count: 0
  slug: amazon-codeguru-profiler-post-agent-profile-response
- name: Principal
  property_count: 0
  slug: amazon-codeguru-profiler-principal
- name: Principals
  property_count: 0
  slug: amazon-codeguru-profiler-principals
- name: ProfileTime
  property_count: 1
  slug: amazon-codeguru-profiler-profile-time
- name: ProfileTimes
  property_count: 0
  slug: amazon-codeguru-profiler-profile-times
- name: ProfilingGroupArn
  property_count: 0
  slug: amazon-codeguru-profiler-profiling-group-arn
- name: ProfilingGroupDescription
  property_count: 8
  slug: amazon-codeguru-profiler-profiling-group-description
- name: ProfilingGroupDescriptions
  property_count: 0
  slug: amazon-codeguru-profiler-profiling-group-descriptions
- name: ProfilingGroupName
  property_count: 0
  slug: amazon-codeguru-profiler-profiling-group-name
- name: ProfilingGroupNames
  property_count: 0
  slug: amazon-codeguru-profiler-profiling-group-names
- name: ProfilingStatus
  property_count: 3
  slug: amazon-codeguru-profiler-profiling-status
- name: PutPermissionRequest
  property_count: 2
  slug: amazon-codeguru-profiler-put-permission-request
- name: PutPermissionResponse
  property_count: 2
  slug: amazon-codeguru-profiler-put-permission-response
- name: Recommendation
  property_count: 6
  slug: amazon-codeguru-profiler-recommendation
- name: Recommendations
  property_count: 0
  slug: amazon-codeguru-profiler-recommendations
- name: RemoveNotificationChannelRequest
  property_count: 0
  slug: amazon-codeguru-profiler-remove-notification-channel-request
- name: RemoveNotificationChannelResponse
  property_count: 1
  slug: amazon-codeguru-profiler-remove-notification-channel-response
- name: RemovePermissionRequest
  property_count: 0
  slug: amazon-codeguru-profiler-remove-permission-request
- name: RemovePermissionResponse
  property_count: 2
  slug: amazon-codeguru-profiler-remove-permission-response
- name: RevisionId
  property_count: 0
  slug: amazon-codeguru-profiler-revision-id
- name: String
  property_count: 0
  slug: amazon-codeguru-profiler-string
- name: Strings
  property_count: 0
  slug: amazon-codeguru-profiler-strings
- name: SubmitFeedbackRequest
  property_count: 2
  slug: amazon-codeguru-profiler-submit-feedback-request
- name: SubmitFeedbackResponse
  property_count: 0
  slug: amazon-codeguru-profiler-submit-feedback-response
- name: TagKeys
  property_count: 0
  slug: amazon-codeguru-profiler-tag-keys
- name: TagResourceRequest
  property_count: 1
  slug: amazon-codeguru-profiler-tag-resource-request
- name: TagResourceResponse
  property_count: 0
  slug: amazon-codeguru-profiler-tag-resource-response
- name: TagsMap
  property_count: 0
  slug: amazon-codeguru-profiler-tags-map
- name: TargetFrame
  property_count: 0
  slug: amazon-codeguru-profiler-target-frame
- name: TargetFrames
  property_count: 0
  slug: amazon-codeguru-profiler-target-frames
- name: ThreadStates
  property_count: 0
  slug: amazon-codeguru-profiler-thread-states
- name: Timestamp
  property_count: 0
  slug: amazon-codeguru-profiler-timestamp
- name: TimestampStructure
  property_count: 1
  slug: amazon-codeguru-profiler-timestamp-structure
- name: UnprocessedEndTimeMap
  property_count: 0
  slug: amazon-codeguru-profiler-unprocessed-end-time-map
- name: UntagResourceRequest
  property_count: 0
  slug: amazon-codeguru-profiler-untag-resource-request
- name: UntagResourceResponse
  property_count: 0
  slug: amazon-codeguru-profiler-untag-resource-response
- name: UpdateProfilingGroupRequest
  property_count: 1
  slug: amazon-codeguru-profiler-update-profiling-group-request
- name: UpdateProfilingGroupResponse
  property_count: 1
  slug: amazon-codeguru-profiler-update-profiling-group-response
- name: UserFeedback
  property_count: 1
  slug: amazon-codeguru-profiler-user-feedback
json_structures:
- name: Amazon CodeGuru Profiler Action Group Structure
  property_count: 0
  slug: amazon-codeguru-profiler-action-group-structure
- name: Amazon CodeGuru Profiler Add Notification Channels Request Structure
  property_count: 1
  slug: amazon-codeguru-profiler-add-notification-channels-request-structure
- name: Amazon CodeGuru Profiler Add Notification Channels Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-add-notification-channels-response-structure
- name: Amazon CodeGuru Profiler Agent Configuration Structure
  property_count: 3
  slug: amazon-codeguru-profiler-agent-configuration-structure
- name: Amazon CodeGuru Profiler Agent Orchestration Config Structure
  property_count: 1
  slug: amazon-codeguru-profiler-agent-orchestration-config-structure
- name: Amazon CodeGuru Profiler Agent Parameter Field Structure
  property_count: 0
  slug: amazon-codeguru-profiler-agent-parameter-field-structure
- name: Amazon CodeGuru Profiler Agent Parameters Structure
  property_count: 0
  slug: amazon-codeguru-profiler-agent-parameters-structure
- name: Amazon CodeGuru Profiler Agent Profile Structure
  property_count: 0
  slug: amazon-codeguru-profiler-agent-profile-structure
- name: Amazon CodeGuru Profiler Aggregated Profile Structure
  property_count: 0
  slug: amazon-codeguru-profiler-aggregated-profile-structure
- name: Amazon CodeGuru Profiler Aggregated Profile Time Structure
  property_count: 2
  slug: amazon-codeguru-profiler-aggregated-profile-time-structure
- name: Amazon CodeGuru Profiler Aggregation Period Structure
  property_count: 0
  slug: amazon-codeguru-profiler-aggregation-period-structure
- name: Amazon CodeGuru Profiler Anomalies Structure
  property_count: 0
  slug: amazon-codeguru-profiler-anomalies-structure
- name: Amazon CodeGuru Profiler Anomaly Instance Id Structure
  property_count: 0
  slug: amazon-codeguru-profiler-anomaly-instance-id-structure
- name: Amazon CodeGuru Profiler Anomaly Instance Structure
  property_count: 4
  slug: amazon-codeguru-profiler-anomaly-instance-structure
- name: Amazon CodeGuru Profiler Anomaly Instances Structure
  property_count: 0
  slug: amazon-codeguru-profiler-anomaly-instances-structure
- name: Amazon CodeGuru Profiler Anomaly Structure
  property_count: 3
  slug: amazon-codeguru-profiler-anomaly-structure
- name: Amazon CodeGuru Profiler Batch Get Frame Metric Data Request Structure
  property_count: 1
  slug: amazon-codeguru-profiler-batch-get-frame-metric-data-request-structure
- name: Amazon CodeGuru Profiler Batch Get Frame Metric Data Response Structure
  property_count: 6
  slug: amazon-codeguru-profiler-batch-get-frame-metric-data-response-structure
- name: Amazon CodeGuru Profiler Boolean Structure
  property_count: 0
  slug: amazon-codeguru-profiler-boolean-structure
- name: Amazon CodeGuru Profiler Channel Id Structure
  property_count: 0
  slug: amazon-codeguru-profiler-channel-id-structure
- name: Amazon CodeGuru Profiler Channel Structure
  property_count: 3
  slug: amazon-codeguru-profiler-channel-structure
- name: Amazon CodeGuru Profiler Channel Uri Structure
  property_count: 0
  slug: amazon-codeguru-profiler-channel-uri-structure
- name: Amazon CodeGuru Profiler Channels Structure
  property_count: 0
  slug: amazon-codeguru-profiler-channels-structure
- name: Amazon CodeGuru Profiler Client Token Structure
  property_count: 0
  slug: amazon-codeguru-profiler-client-token-structure
- name: Amazon CodeGuru Profiler Compute Platform Structure
  property_count: 0
  slug: amazon-codeguru-profiler-compute-platform-structure
- name: Amazon CodeGuru Profiler Configure Agent Request Structure
  property_count: 2
  slug: amazon-codeguru-profiler-configure-agent-request-structure
- name: Amazon CodeGuru Profiler Configure Agent Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-configure-agent-response-structure
- name: Amazon CodeGuru Profiler Create Profiling Group Request Structure
  property_count: 4
  slug: amazon-codeguru-profiler-create-profiling-group-request-structure
- name: Amazon CodeGuru Profiler Create Profiling Group Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-create-profiling-group-response-structure
- name: Amazon CodeGuru Profiler Delete Profiling Group Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-delete-profiling-group-request-structure
- name: Amazon CodeGuru Profiler Delete Profiling Group Response Structure
  property_count: 0
  slug: amazon-codeguru-profiler-delete-profiling-group-response-structure
- name: Amazon CodeGuru Profiler Describe Profiling Group Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-describe-profiling-group-request-structure
- name: Amazon CodeGuru Profiler Describe Profiling Group Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-describe-profiling-group-response-structure
- name: Amazon CodeGuru Profiler Double Structure
  property_count: 0
  slug: amazon-codeguru-profiler-double-structure
- name: Amazon CodeGuru Profiler Event Publisher Structure
  property_count: 0
  slug: amazon-codeguru-profiler-event-publisher-structure
- name: Amazon CodeGuru Profiler Event Publishers Structure
  property_count: 0
  slug: amazon-codeguru-profiler-event-publishers-structure
- name: Amazon CodeGuru Profiler Feedback Type Structure
  property_count: 0
  slug: amazon-codeguru-profiler-feedback-type-structure
- name: Amazon CodeGuru Profiler Findings Report Id Structure
  property_count: 0
  slug: amazon-codeguru-profiler-findings-report-id-structure
- name: Amazon CodeGuru Profiler Findings Report Summaries Structure
  property_count: 0
  slug: amazon-codeguru-profiler-findings-report-summaries-structure
- name: Amazon CodeGuru Profiler Findings Report Summary Structure
  property_count: 5
  slug: amazon-codeguru-profiler-findings-report-summary-structure
- name: Amazon CodeGuru Profiler Fleet Instance Id Structure
  property_count: 0
  slug: amazon-codeguru-profiler-fleet-instance-id-structure
- name: Amazon CodeGuru Profiler Frame Metric Data Structure
  property_count: 0
  slug: amazon-codeguru-profiler-frame-metric-data-structure
- name: Amazon CodeGuru Profiler Frame Metric Datum Structure
  property_count: 2
  slug: amazon-codeguru-profiler-frame-metric-datum-structure
- name: Amazon CodeGuru Profiler Frame Metric Structure
  property_count: 3
  slug: amazon-codeguru-profiler-frame-metric-structure
- name: Amazon CodeGuru Profiler Frame Metric Value Structure
  property_count: 0
  slug: amazon-codeguru-profiler-frame-metric-value-structure
- name: Amazon CodeGuru Profiler Frame Metric Values Structure
  property_count: 0
  slug: amazon-codeguru-profiler-frame-metric-values-structure
- name: Amazon CodeGuru Profiler Frame Metrics Structure
  property_count: 0
  slug: amazon-codeguru-profiler-frame-metrics-structure
- name: Amazon CodeGuru Profiler Get Findings Report Account Summary Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-get-findings-report-account-summary-request-structure
- name: Amazon CodeGuru Profiler Get Findings Report Account Summary Response Structure
  property_count: 2
  slug: amazon-codeguru-profiler-get-findings-report-account-summary-response-structure
- name: Amazon CodeGuru Profiler Get Notification Configuration Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-get-notification-configuration-request-structure
- name: Amazon CodeGuru Profiler Get Notification Configuration Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-get-notification-configuration-response-structure
- name: Amazon CodeGuru Profiler Get Policy Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-get-policy-request-structure
- name: Amazon CodeGuru Profiler Get Policy Response Structure
  property_count: 2
  slug: amazon-codeguru-profiler-get-policy-response-structure
- name: Amazon CodeGuru Profiler Get Profile Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-get-profile-request-structure
- name: Amazon CodeGuru Profiler Get Profile Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-get-profile-response-structure
- name: Amazon CodeGuru Profiler Get Recommendations Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-get-recommendations-request-structure
- name: Amazon CodeGuru Profiler Get Recommendations Response Structure
  property_count: 5
  slug: amazon-codeguru-profiler-get-recommendations-response-structure
- name: Amazon CodeGuru Profiler Integer Structure
  property_count: 0
  slug: amazon-codeguru-profiler-integer-structure
- name: Amazon CodeGuru Profiler List Findings Reports Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-list-findings-reports-request-structure
- name: Amazon CodeGuru Profiler List Findings Reports Response Structure
  property_count: 2
  slug: amazon-codeguru-profiler-list-findings-reports-response-structure
- name: Amazon CodeGuru Profiler List Of Timestamps Structure
  property_count: 0
  slug: amazon-codeguru-profiler-list-of-timestamps-structure
- name: Amazon CodeGuru Profiler List Profile Times Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-list-profile-times-request-structure
- name: Amazon CodeGuru Profiler List Profile Times Response Structure
  property_count: 2
  slug: amazon-codeguru-profiler-list-profile-times-response-structure
- name: Amazon CodeGuru Profiler List Profiling Groups Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-list-profiling-groups-request-structure
- name: Amazon CodeGuru Profiler List Profiling Groups Response Structure
  property_count: 3
  slug: amazon-codeguru-profiler-list-profiling-groups-response-structure
- name: Amazon CodeGuru Profiler List Tags For Resource Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-list-tags-for-resource-request-structure
- name: Amazon CodeGuru Profiler List Tags For Resource Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-list-tags-for-resource-response-structure
- name: Amazon CodeGuru Profiler Locale Structure
  property_count: 0
  slug: amazon-codeguru-profiler-locale-structure
- name: Amazon CodeGuru Profiler Match Structure
  property_count: 3
  slug: amazon-codeguru-profiler-match-structure
- name: Amazon CodeGuru Profiler Matches Structure
  property_count: 0
  slug: amazon-codeguru-profiler-matches-structure
- name: Amazon CodeGuru Profiler Max Depth Structure
  property_count: 0
  slug: amazon-codeguru-profiler-max-depth-structure
- name: Amazon CodeGuru Profiler Max Results Structure
  property_count: 0
  slug: amazon-codeguru-profiler-max-results-structure
- name: Amazon CodeGuru Profiler Metadata Field Structure
  property_count: 0
  slug: amazon-codeguru-profiler-metadata-field-structure
- name: Amazon CodeGuru Profiler Metadata Structure
  property_count: 0
  slug: amazon-codeguru-profiler-metadata-structure
- name: Amazon CodeGuru Profiler Metric Structure
  property_count: 3
  slug: amazon-codeguru-profiler-metric-structure
- name: Amazon CodeGuru Profiler Metric Type Structure
  property_count: 0
  slug: amazon-codeguru-profiler-metric-type-structure
- name: Amazon CodeGuru Profiler Notification Configuration Structure
  property_count: 1
  slug: amazon-codeguru-profiler-notification-configuration-structure
- name: Amazon CodeGuru Profiler Order By Structure
  property_count: 0
  slug: amazon-codeguru-profiler-order-by-structure
- name: Amazon CodeGuru Profiler Pagination Token Structure
  property_count: 0
  slug: amazon-codeguru-profiler-pagination-token-structure
- name: Amazon CodeGuru Profiler Pattern Structure
  property_count: 7
  slug: amazon-codeguru-profiler-pattern-structure
- name: Amazon CodeGuru Profiler Percentage Structure
  property_count: 0
  slug: amazon-codeguru-profiler-percentage-structure
- name: Amazon CodeGuru Profiler Period Structure
  property_count: 0
  slug: amazon-codeguru-profiler-period-structure
- name: Amazon CodeGuru Profiler Post Agent Profile Request Structure
  property_count: 1
  slug: amazon-codeguru-profiler-post-agent-profile-request-structure
- name: Amazon CodeGuru Profiler Post Agent Profile Response Structure
  property_count: 0
  slug: amazon-codeguru-profiler-post-agent-profile-response-structure
- name: Amazon CodeGuru Profiler Principal Structure
  property_count: 0
  slug: amazon-codeguru-profiler-principal-structure
- name: Amazon CodeGuru Profiler Principals Structure
  property_count: 0
  slug: amazon-codeguru-profiler-principals-structure
- name: Amazon CodeGuru Profiler Profile Time Structure
  property_count: 1
  slug: amazon-codeguru-profiler-profile-time-structure
- name: Amazon CodeGuru Profiler Profile Times Structure
  property_count: 0
  slug: amazon-codeguru-profiler-profile-times-structure
- name: Amazon CodeGuru Profiler Profiling Group Arn Structure
  property_count: 0
  slug: amazon-codeguru-profiler-profiling-group-arn-structure
- name: Amazon CodeGuru Profiler Profiling Group Description Structure
  property_count: 8
  slug: amazon-codeguru-profiler-profiling-group-description-structure
- name: Amazon CodeGuru Profiler Profiling Group Descriptions Structure
  property_count: 0
  slug: amazon-codeguru-profiler-profiling-group-descriptions-structure
- name: Amazon CodeGuru Profiler Profiling Group Name Structure
  property_count: 0
  slug: amazon-codeguru-profiler-profiling-group-name-structure
- name: Amazon CodeGuru Profiler Profiling Group Names Structure
  property_count: 0
  slug: amazon-codeguru-profiler-profiling-group-names-structure
- name: Amazon CodeGuru Profiler Profiling Status Structure
  property_count: 3
  slug: amazon-codeguru-profiler-profiling-status-structure
- name: Amazon CodeGuru Profiler Put Permission Request Structure
  property_count: 2
  slug: amazon-codeguru-profiler-put-permission-request-structure
- name: Amazon CodeGuru Profiler Put Permission Response Structure
  property_count: 2
  slug: amazon-codeguru-profiler-put-permission-response-structure
- name: Amazon CodeGuru Profiler Recommendation Structure
  property_count: 6
  slug: amazon-codeguru-profiler-recommendation-structure
- name: Amazon CodeGuru Profiler Recommendations Structure
  property_count: 0
  slug: amazon-codeguru-profiler-recommendations-structure
- name: Amazon CodeGuru Profiler Remove Notification Channel Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-remove-notification-channel-request-structure
- name: Amazon CodeGuru Profiler Remove Notification Channel Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-remove-notification-channel-response-structure
- name: Amazon CodeGuru Profiler Remove Permission Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-remove-permission-request-structure
- name: Amazon CodeGuru Profiler Remove Permission Response Structure
  property_count: 2
  slug: amazon-codeguru-profiler-remove-permission-response-structure
- name: Amazon CodeGuru Profiler Revision Id Structure
  property_count: 0
  slug: amazon-codeguru-profiler-revision-id-structure
- name: Amazon CodeGuru Profiler String Structure
  property_count: 0
  slug: amazon-codeguru-profiler-string-structure
- name: Amazon CodeGuru Profiler Strings Structure
  property_count: 0
  slug: amazon-codeguru-profiler-strings-structure
- name: Amazon CodeGuru Profiler Submit Feedback Request Structure
  property_count: 2
  slug: amazon-codeguru-profiler-submit-feedback-request-structure
- name: Amazon CodeGuru Profiler Submit Feedback Response Structure
  property_count: 0
  slug: amazon-codeguru-profiler-submit-feedback-response-structure
- name: Amazon CodeGuru Profiler Tag Keys Structure
  property_count: 0
  slug: amazon-codeguru-profiler-tag-keys-structure
- name: Amazon CodeGuru Profiler Tag Resource Request Structure
  property_count: 1
  slug: amazon-codeguru-profiler-tag-resource-request-structure
- name: Amazon CodeGuru Profiler Tag Resource Response Structure
  property_count: 0
  slug: amazon-codeguru-profiler-tag-resource-response-structure
- name: Amazon CodeGuru Profiler Tags Map Structure
  property_count: 0
  slug: amazon-codeguru-profiler-tags-map-structure
- name: Amazon CodeGuru Profiler Target Frame Structure
  property_count: 0
  slug: amazon-codeguru-profiler-target-frame-structure
- name: Amazon CodeGuru Profiler Target Frames Structure
  property_count: 0
  slug: amazon-codeguru-profiler-target-frames-structure
- name: Amazon CodeGuru Profiler Thread States Structure
  property_count: 0
  slug: amazon-codeguru-profiler-thread-states-structure
- name: Amazon CodeGuru Profiler Timestamp Structure Structure
  property_count: 1
  slug: amazon-codeguru-profiler-timestamp-structure-structure
- name: Amazon CodeGuru Profiler Timestamp Structure
  property_count: 0
  slug: amazon-codeguru-profiler-timestamp-structure
- name: Amazon CodeGuru Profiler Unprocessed End Time Map Structure
  property_count: 0
  slug: amazon-codeguru-profiler-unprocessed-end-time-map-structure
- name: Amazon CodeGuru Profiler Untag Resource Request Structure
  property_count: 0
  slug: amazon-codeguru-profiler-untag-resource-request-structure
- name: Amazon CodeGuru Profiler Untag Resource Response Structure
  property_count: 0
  slug: amazon-codeguru-profiler-untag-resource-response-structure
- name: Amazon CodeGuru Profiler Update Profiling Group Request Structure
  property_count: 1
  slug: amazon-codeguru-profiler-update-profiling-group-request-structure
- name: Amazon CodeGuru Profiler Update Profiling Group Response Structure
  property_count: 1
  slug: amazon-codeguru-profiler-update-profiling-group-response-structure
- name: Amazon CodeGuru Profiler User Feedback Structure
  property_count: 1
  slug: amazon-codeguru-profiler-user-feedback-structure
jsonld:
- class_count: 71
  name: Amazon Codeguru Profiler Context
  property_count: 71
  slug: amazon-codeguru-profiler-context
layout: provider
modified: '2026-09-01'
name: Amazon CodeGuru Profiler
nav: Providers
network: true
overview: 'Amazon CodeGuru Profiler is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Internal API, Tags API, and Profiling Groups API. Tagged areas include Amazon, Amazon Web Services, Application Performance, Profiling, and DevOps.


  The Amazon CodeGuru Profiler catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Amazon CodeGuru Profiler''s developer surface includes getting-started guide, pricing, developer console, developer portal, documentation, engineering blog, signup flow, and 55 more developer resources.'
plans:
- name: Amazon CodeGuru Profiler Plans Pricing
  plan_count: 4
  slug: amazon-codeguru-profiler-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Amazon CodeGuru Profiler Rate Limits
  slug: amazon-codeguru-profiler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amazon CodeGuru Profiler — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amazon-codeguru-profiler-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Amazon CodeGuru Profiler API Rules
  rule_count: 58
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 2
  slug: amazon-codeguru-profiler-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Amazon CodeGuru Profiler API Rules
  rule_count: 16
  severity_counts:
    error: 5
    hint: 0
    info: 2
    warn: 9
  slug: amazon-codeguru-profiler-spectral-rules
score:
  band: exemplar
  composite: 82.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 80.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 82.47
  coverage:
    artifact_dirs: 46
    catalog_earned: 92.0
    catalog_earned_first_party: 20.0
    catalog_gap: 23.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 45.5
    contract_quality: 85.2
    developer_ergonomics: 82.0
    discoverability: 91.1
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 82.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/amazon-codeguru-profiler/amazon-codeguru-profiler-2026-07-25T195956.png
security:
- kind: authentication
  name: Amazon CodeGuru Profiler Authentication
  slug: amazon-codeguru-profiler-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon CodeGuru Profiler Domain Security
  slug: amazon-codeguru-profiler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon CodeGuru Profiler Vulnerability Disclosure
  slug: amazon-codeguru-profiler-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Amazon CodeGuru Profiler Trust Center
  slug: amazon-codeguru-profiler-trust-center
  summary_line: PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 3
skills:
- name: amazon-codeguru-profiler-configure-anomaly-notifications
  slug: amazon-codeguru-profiler-configure-anomaly-notifications
  url: https://artifacts.apis.io/amazon-codeguru-profiler/skills/amazon-codeguru-profiler-configure-anomaly-notifications.md
- name: amazon-codeguru-profiler-onboard-profiling-group
  slug: amazon-codeguru-profiler-onboard-profiling-group
  url: https://artifacts.apis.io/amazon-codeguru-profiler/skills/amazon-codeguru-profiler-onboard-profiling-group.md
- name: amazon-codeguru-profiler-read-recommendations
  slug: amazon-codeguru-profiler-read-recommendations
  url: https://artifacts.apis.io/amazon-codeguru-profiler/skills/amazon-codeguru-profiler-read-recommendations.md
slug: amazon-codeguru-profiler
tags:
- Amazon
- Amazon Web Services
- Application Performance
- Profiling
- DevOps
- Machine Learning
use_cases:
- description: Identify and eliminate the most expensive code paths consuming CPU in live production applications.
  name: Production Performance Optimization
- description: Reduce compute costs by optimizing code that consumes excessive CPU time and cloud resources.
  name: Cost Reduction
- description: Investigate application latency issues by profiling which code paths contribute most to request processing time.
  name: Latency Investigation
website: https://aws.amazon.com/codeguru/profiler/
---
