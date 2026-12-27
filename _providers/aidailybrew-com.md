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
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/aidailybrew-com/llms/aidailybrew-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aidailybrew-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aidailybrew-com/a2a/aidailybrew-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/aidailybrew-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/aidailybrew-com/hosts/aidailybrew-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aidailybrew-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aidailybrew-com/vendors/aidailybrew-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aidailybrew-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aidailybrew-com/security/aidailybrew-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidailybrew-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aidailybrew.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aidailybrew.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aidailybrew.com/terms
- group: commercial
  href: https://artifacts.apis.io/aidailybrew-com/terms/aidailybrew-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aidailybrew-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aidailybrew-com/privacy/aidailybrew-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aidailybrew-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aidailybrew-com/eligibility/aidailybrew-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aidailybrew-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aidailybrew-com/data-license/aidailybrew-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aidailybrew-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: The provider's website offers a newsletter service but provides no public API specification.
  evidence:
  - status: 200
    url: https://aidailybrew.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: AI Daily Brew delivers a concise, five‑minute AI newsletter each weekday, curating the latest models, tools, and tactics for builders, operators, and founders. The free subscription provides a quick signal‑to‑noise filter, highlighting what’s shipped, what matters, and what to ignore, with links to source receipts and practical insights for AI product development.
image: https://aidailybrew.com/og/default.png
layout: provider
modified: '2026-11-01'
name: AI Daily Brew
nav: Providers
network: true
overview: AI Daily Brew is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Newsletters, Daily, Builders, and Technology.
random_paper: 9
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aidailybrew-com/aidailybrew-com-2026-12-08T092111.png
security:
- kind: domain-security
  name: AI Daily Brew Domain Security
  slug: aidailybrew-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aidailybrew-com
tags:
- Artificial Intelligence
- Newsletters
- Daily
- Builders
- Technology
website: https://aidailybrew.com/
---
