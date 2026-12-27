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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/feno/llms/feno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feno-llms.txt
- group: agent
  href: https://artifacts.apis.io/feno/well-known/feno-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feno-well-known.yml
- group: other
  href: https://artifacts.apis.io/feno/hosts/feno-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feno-hosts.yml
- group: other
  href: https://artifacts.apis.io/feno/vendors/feno-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feno-vendors.yml
- group: auth
  href: https://artifacts.apis.io/feno/security/feno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feno.co
- group: company
  title: ''
  type: Blog
  url: https://feno.co/blogs/news
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://feno.co/pages/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feno.co/pages/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://feno.co/pages/contact
- group: commercial
  href: https://artifacts.apis.io/feno/terms/feno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/feno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/feno/privacy/feno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/feno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/feno/eligibility/feno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/feno-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/feno/ai-preferences/feno-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/feno-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/feno/data-license/feno-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/feno-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 0
    url: https://api.feno.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Feno is an oral‑care brand and maker of the Feno Smartbrush — the world’s first AI‑connected electric toothbrush. The Smartbrush uses artificial intelligence to provide smarter, more insightful brushing, cleaning every tooth at once for faster, more effective oral hygiene. Founded to bring advanced technology to everyday dental care, Feno combines hardware, software, and data analytics to improve oral health outcomes for consumers.
image: https://feno.co/cdn/shop/files/Group_1597880995.png?v=1785506308
layout: provider
modified: '2026-10-29'
name: Feno
nav: Providers
network: true
overview: 'Feno is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Oral Care, Health Tech, Smartbrush, and Artificial Intelligence.


  Feno''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.6
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/feno/feno-2026-11-03T131946.png
security:
- kind: domain-security
  name: Feno Domain Security
  slug: feno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feno
tags:
- Company
- Oral Care
- Health Tech
- Smartbrush
- Artificial Intelligence
- Consumer Electronics
website: https://feno.co
---
