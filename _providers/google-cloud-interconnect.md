---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Google Cloud Interconnect Agentic Access
  operation_count: 6
  slug: google-cloud-interconnect-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage VLAN attachments for interconnects
  name: Google Cloud Interconnect InterconnectAttachments API
  phrasing_intents:
  - id: listInterconnectAttachments
    intent: List interconnect attachments in a region
    question: Which interconnect attachments are available in a region?
  phrasing_ops: 1
  slug: google-cloud-interconnect-interconnectattachments-api
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Query available interconnect locations
  name: Google Cloud Interconnect InterconnectLocations API
  phrasing_intents:
  - id: listInterconnectLocations
    intent: List interconnect locations
    question: Which colocation facilities can I order a dedicated interconnect from?
  phrasing_ops: 1
  slug: google-cloud-interconnect-interconnectlocations-api
- baseURL: https://compute.googleapis.com/compute/v1
  baseurl_source: declared
  description: Manage interconnect connections
  name: Google Cloud Interconnect Interconnects API
  phrasing_intents:
  - id: listInterconnects
    intent: List interconnects in a project
    question: Which interconnects are available in my project?
  - id: createInterconnect
    intent: Create an interconnect
    question: How do I create a dedicated interconnect to my on-premises network?
  - id: getInterconnect
    intent: Get an interconnect
    question: What type and state is a specific interconnect?
  - id: deleteInterconnect
    intent: Delete an interconnect
    question: How do I delete an interconnect I no longer use?
  phrasing_ops: 4
  slug: google-cloud-interconnect-interconnects-api
artifact_total: 21
collections:
- collection_type: postman
  name: Google Cloud Interconnect InterconnectAttachments API
  slug: postman-google-cloud-interconnect-interconnectattachments-api
- collection_type: postman
  name: Google Cloud Interconnect InterconnectAttachments InterconnectLocations API
  slug: postman-google-cloud-interconnect-interconnectlocations-api
- collection_type: postman
  name: Google Cloud Interconnect InterconnectAttachments Interconnects API
  slug: postman-google-cloud-interconnect-interconnects-api
- collection_type: open
  name: Google Cloud Interconnect InterconnectAttachments API
  slug: open-google-cloud-interconnect-interconnectattachments-api
- collection_type: open
  name: Google Cloud Interconnect InterconnectAttachments InterconnectLocations API
  slug: open-google-cloud-interconnect-interconnectlocations-api
- collection_type: open
  name: Google Cloud Interconnect InterconnectAttachments Interconnects API
  slug: open-google-cloud-interconnect-interconnects-api
- collection_type: open
  name: Google Cloud Interconnect API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/rules/google-cloud-interconnect-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-interconnect-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/rules/google-cloud-interconnect-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-interconnect-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/json-ld/google-cloud-interconnect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-cloud-interconnect-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/vocabulary/google-cloud-interconnect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-interconnect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/data-model/google-cloud-interconnect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-interconnect-data-model.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-interconnect/cli/google-cloud-interconnect-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-interconnect-cli.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-interconnect/changelog/google-cloud-interconnect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-interconnect-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/conventions/google-cloud-interconnect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-cloud-interconnect-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/conventions/google-cloud-interconnect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-interconnect-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/lifecycle/google-cloud-interconnect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-interconnect-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/conformance/google-cloud-interconnect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-interconnect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-interconnect/llms/google-cloud-interconnect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-interconnect-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-cloud-interconnect/well-known/google-cloud-interconnect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-interconnect-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-interconnect/well-known/google-cloud-interconnect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-interconnect-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-interconnect/hosts/google-cloud-interconnect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-interconnect-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-interconnect/packages/google-cloud-interconnect-packages.yml
  title: ''
  type: SDKs
  url: packages/google-cloud-interconnect-packages.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-interconnect/packages/google-cloud-interconnect-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-interconnect-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1580488676:1794450185495695
- group: operate
  href: https://artifacts.apis.io/google-cloud-interconnect/rate-limits/google-cloud-interconnect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-interconnect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-interconnect/finops/google-cloud-interconnect-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-interconnect-finops.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-interconnect/plans/google-cloud-interconnect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-interconnect-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: other
  href: https://artifacts.apis.io/google-cloud-interconnect/capabilities/google-cloud-interconnect-capability-edges.yml
  title: Google Cloud Interconnect Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-interconnect-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-interconnect/overview
- group: agent
  href: https://artifacts.apis.io/google-cloud-interconnect/agentic-access/google-cloud-interconnect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-interconnect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-interconnect/security/google-cloud-interconnect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-interconnect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-interconnect/security/google-cloud-interconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-interconnect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-interconnect/authentication/google-cloud-interconnect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-interconnect-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-interconnect/scopes/google-cloud-interconnect-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-interconnect-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/network-connectivity/docs/interconnect
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/network-connectivity/docs/interconnect/how-to
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/network-connectivity/docs/interconnect
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/network-connectivity/docs/interconnect/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/network-connectivity/docs/interconnect/support
- group: design
  href: https://artifacts.apis.io/google-cloud-interconnect/json-ld/json-ld.yml
  title: ''
  type: JSONLDContext
  url: json-ld/json-ld.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-interconnect/terms/google-cloud-interconnect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-interconnect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-interconnect/eligibility/google-cloud-interconnect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-interconnect-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-interconnect/data-license/google-cloud-interconnect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-interconnect-data-license.yml
created: '2026-03-13'
description: Google Cloud Interconnect provides high-bandwidth, low-latency connections between your on-premises network and Google Cloud, enabling hybrid cloud architectures through dedicated or partner interconnect options.
finops:
- has_sources: true
  method: derived
  name: Google Cloud Interconnect Finops
  primary_unit: hour per vlan attachment
  service_category: ''
  slug: google-cloud-interconnect-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-cloud-interconnect.png
jsonld:
- class_count: 5
  name: Google Cloud Interconnect Context
  property_count: 13
  slug: google-cloud-interconnect-context
layout: provider
modified: '2026-05-19'
name: Google Cloud Interconnect
nav: Providers
network: true
overview: 'Google Cloud Interconnect publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: InterconnectAttachments API, InterconnectLocations API, and Interconnects API. Tagged areas include Dedicated Connectivity, Google Cloud, Hybrid Cloud, Interconnect, and Networking.


  The Google Cloud Interconnect catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Google Cloud Interconnect''s developer surface includes CLI, changelog, sandbox, authentication, developer portal, getting-started guide, documentation, and 39 more developer resources.'
plans:
- name: Google Cloud Interconnect Plans Pricing
  plan_count: 26
  slug: google-cloud-interconnect-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Google Cloud Interconnect Rate Limits
  slug: google-cloud-interconnect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Cloud Interconnect — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-cloud-interconnect-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Google Cloud Interconnect API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: google-cloud-interconnect-rules
scopes:
- name: Google Cloud Interconnect Scopes
  scope_count: 2
  slug: google-cloud-interconnect-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.13
  coverage:
    artifact_dirs: 40
    catalog_earned: 77.2
    catalog_earned_first_party: 12.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 70.9
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-interconnect/google-cloud-interconnect-2026-06-20T182115.png
security:
- kind: authentication
  name: Google Cloud Interconnect Authentication
  slug: google-cloud-interconnect-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Google Cloud Interconnect Domain Security
  slug: google-cloud-interconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Interconnect Vulnerability Disclosure
  slug: google-cloud-interconnect-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-cloud-interconnect
tags:
- Dedicated Connectivity
- Google Cloud
- Hybrid Cloud
- Interconnect
- Networking
website: https://www.google.com/
---
