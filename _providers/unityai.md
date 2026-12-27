---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: UnityAI Agentic Access
  operation_count: 48
  slug: unityai-agentic-access
  summary_line: 48 operations · 27 acting
api_count: 2
apis:
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Call Centers API from UnityAI, for call centers.
  name: UnityAI Call Centers API
  slug: unityai-call-centers-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Calls API from UnityAI, for calls.
  name: UnityAI Calls API
  slug: unityai-calls-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Campaigns API from UnityAI, for campaigns.
  name: UnityAI Campaigns API
  slug: unityai-campaigns-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Credentials API from UnityAI, for credentials.
  name: UnityAI Credentials API
  slug: unityai-credentials-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Jobs API from UnityAI, for jobs.
  name: UnityAI Jobs API
  slug: unityai-jobs-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Locations API from UnityAI, for locations.
  name: UnityAI Locations API
  slug: unityai-locations-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Organizations API from UnityAI, for organizations.
  name: UnityAI Organizations API
  slug: unityai-organizations-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Phone Numbers API from UnityAI, for phone numbers.
  name: UnityAI Phone Numbers API
  slug: unityai-phone-numbers-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Practitioners API from UnityAI, for practitioners.
  name: UnityAI Practitioners API
  slug: unityai-practitioners-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Strategies API from UnityAI, for strategies.
  name: UnityAI Strategies API
  slug: unityai-strategies-api
- baseURL: https://api.unityai.co
  baseurl_source: declared
  description: The Tasks API from UnityAI, for tasks.
  name: UnityAI Tasks API
  slug: unityai-tasks-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/unityai/agentic-access/unityai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unityai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/unityai/rules/unityai-rules.yml
  title: ''
  type: Spectral
  url: rules/unityai-rules.yml
- group: design
  href: https://artifacts.apis.io/unityai/json-ld/unityai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unityai-context.jsonld
- group: design
  href: https://artifacts.apis.io/unityai/vocabulary/unityai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unityai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unityai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unityai/data-model/unityai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unityai-data-model.yml
- group: design
  href: https://artifacts.apis.io/unityai/conventions/unityai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/unityai-conventions.yml
- group: design
  href: https://artifacts.apis.io/unityai/conventions/unityai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unityai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/unityai/authentication/unityai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unityai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/unityai/lifecycle/unityai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/unityai-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unityai.co/
- group: design
  href: https://artifacts.apis.io/unityai/lifecycle/unityai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unityai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unityai/errors/unityai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/unityai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/unityai/errors/unityai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unityai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unityai/conformance/unityai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unityai-conformance.yml
- group: other
  href: https://artifacts.apis.io/unityai/overlays/unityai-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unityai-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/unityai/hosts/unityai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unityai-hosts.yml
- group: build
  href: https://artifacts.apis.io/unityai/integrations/unityai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unityai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unityai/vendors/unityai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unityai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unityai/security/unityai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unityai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.unityai.co/
- group: company
  title: ''
  type: Blog
  url: https://www.unityai.co/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.unityai.co/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.unityai.co/careers/
- group: company
  title: ''
  type: About
  url: https://www.unityai.co/company/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.unityai.co/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.unityai.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.unityai.co/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unityai
created: '2026-12-24'
description: 'UnityAI is a Nashville, Tennessee healthcare technology company founded in 2023 by former health system operators. It describes itself as experts in complex hospital patient logistics, powering autonomous operations for healthcare: it partners with health systems, academic medical centers and cancer institutes to build, package and operate productized workflows for patient access, transfers, bed management, logistics and throughput. No public developer API is advertised on its site.'
image: https://www.unityai.co/images/opengraph_home.jpg
json_schemas:
- name: CallCenter
  property_count: 13
  slug: unityai-call-center
- name: Call
  property_count: 14
  slug: unityai-call
- name: Campaign
  property_count: 10
  slug: unityai-campaign
- name: CreateCallCenterBody
  property_count: 10
  slug: unityai-create-call-center-body
- name: Strategy
  property_count: 7
  slug: unityai-strategy
- name: Task
  property_count: 11
  slug: unityai-task
jsonld:
- class_count: 89
  name: Unityai Context
  property_count: 114
  slug: unityai-context
layout: provider
modified: '2026-12-24'
name: UnityAI
nav: Providers
network: true
overview: 'UnityAI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Call Centers API, Calls API, Campaigns API, and 8 more. Tagged areas include Company, Healthcare, Artificial Intelligence, Hospital Operations, and Patient Flow.


  The UnityAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UnityAI''s developer surface includes authentication, engineering blog, support, and 26 more developer resources.'
plans:
- name: UnityAI Plans Pricing
  plan_count: 0
  slug: unityai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: UnityAI Rate Limits
  slug: unityai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: UnityAI API Rules
  rule_count: 50
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 9
  slug: unityai-rules
score:
  band: developing
  composite: 48.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 12.1
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 45.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.38
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 35.6
    contract_quality: 83.7
    developer_ergonomics: 29.7
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: UnityAI Authentication
  slug: unityai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UnityAI Domain Security
  slug: unityai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: unityai-call-centers-create-and-retrieve
  slug: unityai-call-centers-create-and-retrieve
  url: https://artifacts.apis.io/unityai/skills/unityai-call-centers-create-and-retrieve.md
- name: unityai-cancel-outreach
  slug: unityai-cancel-outreach
  url: https://artifacts.apis.io/unityai/skills/unityai-cancel-outreach.md
- name: unityai-create-and-start-campaign
  slug: unityai-create-and-start-campaign
  url: https://artifacts.apis.io/unityai/skills/unityai-create-and-start-campaign.md
- name: unityai-provision-call-center
  slug: unityai-provision-call-center
  url: https://artifacts.apis.io/unityai/skills/unityai-provision-call-center.md
- name: unityai-review-calls
  slug: unityai-review-calls
  url: https://artifacts.apis.io/unityai/skills/unityai-review-calls.md
- name: unityai-run-campaign-outreach
  slug: unityai-run-campaign-outreach
  url: https://artifacts.apis.io/unityai/skills/unityai-run-campaign-outreach.md
slug: unityai
tags:
- Company
- Healthcare
- Artificial Intelligence
- Hospital Operations
- Patient Flow
- Patient Logistics
- Workflow Automation
website: https://www.unityai.co/
---
