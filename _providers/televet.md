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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/televet/plans/televet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/televet-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/televet/llms/televet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/televet-llms.txt
- group: other
  href: https://artifacts.apis.io/televet/hosts/televet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/televet-hosts.yml
- group: other
  href: https://artifacts.apis.io/televet/vendors/televet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/televet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://otto.vet/terms-clinics/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.otto.vet/
- group: start
  title: ''
  type: SignUp
  url: https://otto.vet/sign-up/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://otto.vet/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.otto.vet/settings-and-features-in-otto-flow/8D1SicCC5JuuDZdLKcwKnd/website-widget-setup-for-google-tag-manager/8u4BHJK2cgjnU9nTNuWbCA
- group: docs
  title: ''
  type: Documentation
  url: https://help.otto.vet/
- group: auth
  href: https://artifacts.apis.io/televet/security/televet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/televet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://otto.vet
coverage:
  checked: '2026-12-23'
  detail: Main site otto.vet returns HTML pages with no machine‑readable spec; attempts to fetch common spec URLs returned 404 or bot‑protected responses.
  evidence:
  - status: 404
    url: https://otto.vet/openapi.json
  - status: 404
    url: https://otto.vet/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-23'
description: Televet provides a veterinary workflow platform called Otto, offering tools for practice management, client communication, AI‑powered scribing, payments, and integrated veterinary software integrations. The company emphasizes improving clinic efficiency, enhancing patient care, and supporting veterinary teams with flexible, innovative technology solutions.
image: https://otto.vet/wp-content/uploads/2024/10/Otto_generic_social_card.png
layout: provider
modified: '2026-12-23'
name: Televet
nav: Providers
network: true
overview: 'Televet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Televet''s developer surface includes signup flow, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Televet Plans Pricing
  plan_count: 3
  slug: televet-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 21.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 46.4
    operational_transparency: 14.3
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
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Televet Domain Security
  slug: televet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: televet
tags:
- Company
website: https://otto.vet
---
