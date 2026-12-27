---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/bluecraneworks-ca/plans/bluecraneworks-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluecraneworks-ca-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bluecraneworks-ca/llms/bluecraneworks-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluecraneworks-ca-llms.txt
- group: auth
  href: https://artifacts.apis.io/bluecraneworks-ca/well-known/bluecraneworks-ca-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bluecraneworks-ca-app-security.txt
- group: agent
  href: https://artifacts.apis.io/bluecraneworks-ca/well-known/bluecraneworks-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluecraneworks-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluecraneworks-ca/hosts/bluecraneworks-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluecraneworks-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluecraneworks-ca/vendors/bluecraneworks-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluecraneworks-ca-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bluecraneworks-ca/security/bluecraneworks-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluecraneworks-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluecraneworks.ca/
- group: docs
  title: ''
  type: Documentation
  url: https://bluecraneworks.ca/index.md
- group: commercial
  title: ''
  type: Pricing
  url: https://bluecraneworks.ca/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bluecraneworks.ca/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bluecraneworks.ca/terms.html
- group: commercial
  href: https://artifacts.apis.io/bluecraneworks-ca/terms/bluecraneworks-ca-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bluecraneworks-ca-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bluecraneworks-ca/privacy/bluecraneworks-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bluecraneworks-ca-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bluecraneworks-ca/eligibility/bluecraneworks-ca-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bluecraneworks-ca-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bluecraneworks-ca/ai-preferences/bluecraneworks-ca-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bluecraneworks-ca-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bluecraneworks-ca/data-license/bluecraneworks-ca-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bluecraneworks-ca-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://bluecraneworks.ca/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-02'
  detail: Blue Crane Works offers managed website services but does not expose a public API.
  evidence:
  - status: 200
    url: https://bluecraneworks.ca/
  reason: tenant-only
  state: none
created: '2026-11-02'
description: Blue Crane Works is a Hamilton, Ontario based digital agency that designs, builds, and operates websites and custom business applications. They offer managed website services with pricing starting at $189 per month, focusing on SEO-friendly, AI‑compatible sites that integrate with tools like ChatGPT and Copilot. Their services include design, development, hosting, domain management, email routing, and ongoing visibility updates.
image: https://bluecraneworks.ca/images/og-blue-crane-works.jpg
layout: provider
modified: '2026-11-02'
name: Blue Crane Works
nav: Providers
network: true
overview: 'Blue Crane Works is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Agency, Web Development, Managed Service, and SEO.


  Blue Crane Works'' developer surface includes documentation, pricing, and 16 more developer resources.'
plans:
- name: Blue Crane Works Plans Pricing
  plan_count: 8
  slug: bluecraneworks-ca-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 24.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.19
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blue Crane Works Domain Security
  slug: bluecraneworks-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bluecraneworks-ca
tags:
- Company
- Digital Agency
- Web Development
- Managed Service
- SEO
- AI Integration
website: https://bluecraneworks.ca/
---
