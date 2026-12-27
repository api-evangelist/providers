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
- group: build
  href: https://artifacts.apis.io/venedy/integrations/venedy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/venedy-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/venedy/plans/venedy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/venedy-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/venedy/security/venedy-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/venedy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/venedy/well-known/venedy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/venedy-security.txt
- group: agent
  href: https://artifacts.apis.io/venedy/well-known/venedy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/venedy-well-known.yml
- group: other
  href: https://artifacts.apis.io/venedy/hosts/venedy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/venedy-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://venedy.io/
- group: start
  title: ''
  type: Login
  url: https://app.venedy.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://venedy.io/en/product.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://venedy.io/en/datenschutz.html
- group: other
  title: ''
  type: Imprint
  url: https://venedy.io/en/impressum.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/venedy
- group: agent
  href: https://artifacts.apis.io/venedy/llms/venedy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venedy-llms.txt
- group: auth
  href: https://artifacts.apis.io/venedy/security/venedy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/venedy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/venedy/security/venedy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venedy-domain-security.yml
coverage:
  checked: '2026-11-25'
  detail: Venedy sells a hosted API security testing platform (app.venedy.io) and publishes no developer API, docs or contract; its llms.txt and sitemap list only product and knowledge pages, and api.venedy.io answers 401 with no documented surface.
  evidence:
  - status: 200
    url: https://venedy.io/llms.txt
  - status: 404
    url: https://venedy.io/docs
  - status: 401
    url: https://api.venedy.io/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: Venedy is an EU-sovereign API security testing platform from Munich, operated by Venedy GmbH. An AI tests a company's APIs like a real attacker, discovers the real API inventory (shadow, phantom, zombie and orphan APIs), chains attacks across multiple identities, and confirms each finding through a debate of four AI agents and a deterministic engine, covering the OWASP API Security Top 10 with DORA/NIS2 evidence. Data is hosted in German data centers (STACKIT).
image: https://venedy.io/assets/img/og-image-en.png?v=20261006
layout: provider
modified: '2026-11-25'
name: Venedy
nav: Providers
network: true
overview: 'Venedy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include API Security, Security Testing, OWASP, DevSecOps, and Compliance.


  Venedy''s developer surface includes pricing and 14 more developer resources.'
plans:
- name: Venedy Plans Pricing
  plan_count: 1
  slug: venedy-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Venedy Rate Limits
  slug: venedy-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 16.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Venedy Domain Security
  slug: venedy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Venedy Vulnerability Disclosure
  slug: venedy-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: venedy
tags:
- API Security
- Security Testing
- OWASP
- DevSecOps
- Compliance
- API Discovery
- Company
website: https://venedy.io/
---
