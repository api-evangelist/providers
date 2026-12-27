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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fonzi-ai/llms/fonzi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fonzi-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/fonzi-ai/well-known/fonzi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fonzi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fonzi-ai/hosts/fonzi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fonzi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fonzi-ai/vendors/fonzi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fonzi-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fonzi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fonzi.ai/privacy
- group: auth
  href: https://artifacts.apis.io/fonzi-ai/security/fonzi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fonzi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fonzi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://fonzi.ai/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fonzi.ai/talent
- group: operate
  title: ''
  type: Support
  url: https://fonzi.ai/support
- group: commercial
  href: https://artifacts.apis.io/fonzi-ai/terms/fonzi-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fonzi-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fonzi-ai/privacy/fonzi-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fonzi-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fonzi-ai/eligibility/fonzi-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fonzi-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fonzi-ai/data-license/fonzi-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fonzi-ai-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: The site provides a hiring community platform with no public API.
  evidence:
  - status: 200
    url: https://fonzi.ai
  reason: not-a-software-company
  state: none
created: '2026-10-30'
description: Fonzi AI is a talent hiring community that connects top AI engineers with fast‑growing startups. The platform enables engineers to discover high‑impact roles, apply quickly, and interview within 24 hours, while startups gain access to a curated pool of AI talent backed by leading investors. Fonzi AI also offers community features, AI‑driven matching, and resources for both candidates and companies.
image: https://fonzi.ai/seo/og-image.png
layout: provider
modified: '2026-10-30'
name: fonzi-ai
nav: Providers
network: true
overview: 'fonzi-ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Hiring, Talent Marketplace, and Startups.


  fonzi-ai''s developer surface includes documentation, support, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.71
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 23.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fonzi-ai/fonzi-ai-2026-11-03T132252.png
security:
- kind: domain-security
  name: fonzi-ai Domain Security
  slug: fonzi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fonzi-ai
tags:
- Company
- Artificial Intelligence
- Hiring
- Talent Marketplace
- Startups
website: https://fonzi.ai/
---
