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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: PitchGhost Agentic Access
  operation_count: 26
  slug: pitchghost-com-agentic-access
  summary_line: 26 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.pitchghost.com
  baseurl_source: declared
  description: The Actions API from PitchGhost — 4 operation(s) for actions.
  name: PitchGhost Actions API
  slug: pitchghost-com-actions-api
- baseURL: https://api.pitchghost.com
  baseurl_source: declared
  description: The Company API from PitchGhost — 1 operation(s) for company.
  name: PitchGhost Company API
  slug: pitchghost-com-company-api
- baseURL: https://api.pitchghost.com
  baseurl_source: declared
  description: The Contacts API from PitchGhost — 2 operation(s) for contacts.
  name: PitchGhost Contacts API
  slug: pitchghost-com-contacts-api
- baseURL: https://api.pitchghost.com
  baseurl_source: declared
  description: The Enrichment API from PitchGhost — 2 operation(s) for enrichment.
  name: PitchGhost Enrichment API
  slug: pitchghost-com-enrichment-api
- baseURL: https://api.pitchghost.com
  baseurl_source: declared
  description: The Finds API from PitchGhost — 6 operation(s) for finds.
  name: PitchGhost Finds API
  slug: pitchghost-com-finds-api
- baseURL: https://api.pitchghost.com
  baseurl_source: declared
  description: The Ghosts API from PitchGhost — 5 operation(s) for ghosts.
  name: PitchGhost Ghosts API
  slug: pitchghost-com-ghosts-api
- baseURL: https://api.pitchghost.com
  baseurl_source: declared
  description: The Scans API from PitchGhost — 2 operation(s) for scans.
  name: PitchGhost Scans API
  slug: pitchghost-com-scans-api
- baseURL: https://api.pitchghost.com
  baseurl_source: declared
  description: The System API from PitchGhost — 1 operation(s) for system.
  name: PitchGhost System API
  slug: pitchghost-com-system-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/pitchghost-com/capabilities/pitchghost-com-capability-edges.yml
  title: PitchGhost Business Capability Map
  type: CapabilityMap
  url: capabilities/pitchghost-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pitchghost-com/agentic-access/pitchghost-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pitchghost-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pitchghost-com/plans/pitchghost-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pitchghost-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pitchghost-com/rules/pitchghost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pitchghost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pitchghost-com/json-ld/pitchghost-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pitchghost-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pitchghost-com/vocabulary/pitchghost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pitchghost-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pitchghost-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pitchghost-com/data-model/pitchghost-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pitchghost-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/pitchghost-com/authentication/pitchghost-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pitchghost-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pitchghost-com/errors/pitchghost-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pitchghost-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pitchghost-com/conformance/pitchghost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pitchghost-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pitchghost-com/llms/pitchghost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pitchghost-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pitchghost-com/well-known/pitchghost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pitchghost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pitchghost-com/hosts/pitchghost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pitchghost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pitchghost-com/vendors/pitchghost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pitchghost-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://pitchghost.com/integrations/webhooks
- group: start
  title: ''
  type: Login
  url: https://app.pitchghost.com/auth/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://pitchghost.com/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.pitchghost.com</span
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PitchGhost
- group: auth
  href: https://artifacts.apis.io/pitchghost-com/security/pitchghost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitchghost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pitchghost.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pitchghost.com/docs
- group: company
  title: ''
  type: Blog
  url: https://pitchghost.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://pitchghost.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitchghost.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitchghost.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://pitchghost.com/contact
created: '2026-11-21'
description: PitchGhost provides advanced social listening for sales, marketing, and communications teams. It monitors LinkedIn, X (Twitter), Reddit, and Facebook for posts relevant to a company, delivering curated alerts so teams can engage with prospects and customers. The platform offers unlimited searches, team collaboration, and integrates with popular CRMs, with a free 7‑day trial and tiered pricing for growing businesses.
image: https://pitchghost.com/og/index.png
json_schemas:
- name: ActionAccountsResponse
  property_count: 2
  slug: pitchghost-com-action-accounts-response
- name: CreateGhostRequest
  property_count: 11
  slug: pitchghost-com-create-ghost-request
- name: FindActionsResponse
  property_count: 5
  slug: pitchghost-com-find-actions-response
- name: PublicSearchEstimateRequest
  property_count: 1
  slug: pitchghost-com-public-search-estimate-request
- name: SearchFindsResponse
  property_count: 2
  slug: pitchghost-com-search-finds-response
- name: UpdateFindResponse
  property_count: 1
  slug: pitchghost-com-update-find-response
jsonld:
- class_count: 33
  name: Pitchghost Com Context
  property_count: 80
  slug: pitchghost-com-context
layout: provider
modified: '2026-11-21'
name: PitchGhost
nav: Providers
network: true
overview: 'PitchGhost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Actions API, Company API, Contacts API, and 5 more. Tagged areas include Company, Social Listening, Marketing, Sales, and Communications.


  The PitchGhost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PitchGhost''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, support, and 22 more developer resources.'
plans:
- name: PitchGhost Plans Pricing
  plan_count: 3
  slug: pitchghost-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PitchGhost API Rules
  rule_count: 55
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 5
  slug: pitchghost-com-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 50.5
    discoverability: 83.9
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PitchGhost Authentication
  slug: pitchghost-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PitchGhost Domain Security
  slug: pitchghost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pitchghost-com
tags:
- Company
- Social Listening
- Marketing
- Sales
- Communications
- Software-as-a-Service
website: https://pitchghost.com/
---
