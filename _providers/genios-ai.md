---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.geniosai.com/
- group: other
  href: https://artifacts.apis.io/genios-ai/hosts/genios-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genios-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/genios-ai/vendors/genios-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genios-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GeniosAI
- group: auth
  href: https://artifacts.apis.io/genios-ai/security/genios-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/genios-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/genios-ai/security/genios-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genios-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geniosai.com/
- group: company
  title: ''
  type: Newsroom
  url: https://geniosai.com/press
- group: auth
  title: ''
  type: Security
  url: https://geniosai.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geniosai.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geniosai.com/terms-of-service
- group: company
  title: ''
  type: Careers
  url: https://geniosai.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://geniosai.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/106436507
created: '2026-12-16'
description: 'GeniosAI (Genios AI, Inc., a Delaware corporation) builds an AI "financial intelligence team" for finance and investment specialists such as investment banking desks: AI analysts that pull comparable companies, build the financial model and draft the memo or deck, with every figure traceable to the source it came from. The company is backed by General Catalyst, with FactSet and Zoom participating in its seed and Series A funding. The public site publishes no developer portal, API documentation or public API.'
image: https://geniosai.com/og-image.png
layout: provider
modified: '2026-12-16'
name: GeniosAI
nav: Providers
network: true
overview: GeniosAI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Financial Services, and Investment Banking.
plans:
- name: GeniosAI Plans Pricing
  plan_count: 0
  slug: genios-ai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: GeniosAI Rate Limits
  slug: genios-ai-rate-limits
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 20.4
      score: 16.7
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GeniosAI Domain Security
  slug: genios-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GeniosAI Trust Center
  slug: genios-ai-trust-center
  summary_line: SOC 2
slug: genios-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Financial Services
- Investment Banking
- Financial Analysis
website: https://geniosai.com/
---
