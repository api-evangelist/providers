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
    agentic_commerce: platform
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/rule-breaker-snacks/llms/rule-breaker-snacks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rule-breaker-snacks-llms.txt
- group: agent
  href: https://artifacts.apis.io/rule-breaker-snacks/well-known/rule-breaker-snacks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rule-breaker-snacks-well-known.yml
- group: other
  href: https://artifacts.apis.io/rule-breaker-snacks/hosts/rule-breaker-snacks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rule-breaker-snacks-hosts.yml
- group: other
  href: https://artifacts.apis.io/rule-breaker-snacks/vendors/rule-breaker-snacks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rule-breaker-snacks-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rulebreakersnacks.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rulebreakersnacks.com/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.rulebreakersnacks.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/rule-breaker-snacks/security/rule-breaker-snacks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rule-breaker-snacks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rulebreakersnacks.com/
coverage:
  checked: '2026-12-21'
  detail: No machine‑readable API specification found on the provider's website.
  evidence:
  - status: 404
    url: https://www.rulebreakersnacks.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Rule Breaker Snacks offers soft‑baked brownies and blondies that are vegan, certified gluten‑free, Kosher, non‑GMO, and free from the top eleven food allergens including peanuts, tree nuts, dairy, eggs, soy, sesame, coconut, mustard, fish, shellfish, and wheat/gluten. Their snack line solves snack time with delicious, allergen‑friendly treats for health‑conscious consumers.
image: http://www.rulebreakersnacks.com/cdn/shop/files/Untitled_design_68.png?v=1700147120
layout: provider
modified: '2026-12-20'
name: Rule Breaker Snacks
nav: Providers
network: true
overview: Rule Breaker Snacks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Snacks, Vegan, Gluten-Free, and Kosher.
random_paper: 25
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rule Breaker Snacks Domain Security
  slug: rule-breaker-snacks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rule-breaker-snacks
tags:
- Company
- Snacks
- Vegan
- Gluten-Free
- Kosher
website: https://www.rulebreakersnacks.com/
---
