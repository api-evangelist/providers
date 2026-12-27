---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/snowstone/security/snowstone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snowstone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/snowstone/security/snowstone-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/snowstone-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/snowstone/llms/snowstone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snowstone-llms.txt
- group: auth
  href: https://artifacts.apis.io/snowstone/well-known/snowstone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snowstone-security.txt
- group: agent
  href: https://artifacts.apis.io/snowstone/well-known/snowstone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snowstone-well-known.yml
- group: other
  href: https://artifacts.apis.io/snowstone/hosts/snowstone-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/snowstone-hosts.yml
- group: other
  href: https://artifacts.apis.io/snowstone/vendors/snowstone-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/snowstone-vendors.yml
- group: auth
  href: https://artifacts.apis.io/snowstone/security/snowstone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snowstone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snowstone/security/snowstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snowstone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snowstone.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snowstone.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snowstone.ai/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cerenovus
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/snowstone-ai/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://snowstone.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://snowstone.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://snowstone.ai/privacy
coverage:
  checked: '2026-12-23'
  detail: Snowstone's own llms.txt indexes every marketing page (solutions, capabilities, trust, demo, careers) and none is developer documentation; it sells read-only data reviews by demo, its app host cerenovus.ai serves the marketing site, and its GitHub org cerenovus has no public repos.
  evidence:
  - status: 200
    url: https://snowstone.ai/llms.txt
  - status: 200
    url: https://snowstone.ai/sitemap.xml
  - status: 200
    url: https://cerenovus.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Snowstone provides AI‑driven operational value creation tools for private equity firms. It offers capabilities such as Operational Diagnostic, Bolt‑on Integration Planning, and Value Creation Planning to operating partners, portfolio company leadership, and performance‑improvement consultants. The platform analyzes company‑wide data to identify inefficiencies, rank improvement ideas, and support evidence‑based decision making.
image: https://snowstone.ai/assets/snowstone-social-card-2026-10.jpg
layout: provider
modified: '2026-12-23'
name: Snowstone
nav: Providers
network: true
overview: Snowstone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Private Equity, Operational Diagnostic, Integration Planning, Value Creation Planning, and Portfolio Operations.
plans:
- name: Snowstone Plans Pricing
  plan_count: 0
  slug: snowstone-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snowstone Domain Security
  slug: snowstone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Snowstone Vulnerability Disclosure
  slug: snowstone-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Snowstone Trust Center
  slug: snowstone-trust-center
  summary_line: trust center published
slug: snowstone
tags:
- Private Equity
- Operational Diagnostic
- Integration Planning
- Value Creation Planning
- Portfolio Operations
- Performance Improvement
website: https://snowstone.ai
---
