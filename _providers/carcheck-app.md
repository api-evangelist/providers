---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/carcheck-app/plans/carcheck-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carcheck-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/carcheck-app/llms/carcheck-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carcheck-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/carcheck-app/well-known/carcheck-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carcheck-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/carcheck-app/hosts/carcheck-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carcheck-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/carcheck-app/vendors/carcheck-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carcheck-app-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://carcheck.app/trust-center
- group: auth
  href: https://artifacts.apis.io/carcheck-app/security/carcheck-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carcheck-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://carcheck.app
- group: docs
  title: ''
  type: Documentation
  url: https://carcheck.app/ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://carcheck.app/pricing
- group: start
  title: ''
  type: Login
  url: https://carcheck.app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carcheck.app/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carcheck.app/terms-of-use
coverage:
  checked: '2026-12-16'
  detail: Car Check sells consumer UK vehicle history reports; its own MCP page says a public MCP server is not available yet and its webhooks page says there is no public webhook endpoint, so no API is published.
  evidence:
  - status: 200
    url: https://carcheck.app/ai/mcp
  - status: 200
    url: https://carcheck.app/integrations/webhooks
  - status: 404
    url: https://carcheck.app/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Car Check is an independent UK used-car history product operated by SHARK INTELLIGENCE - FZCO. From a UK registration or VIN it returns a free summary (vehicle details, MOT and tax status, tests, recorded mileage) and a paid full report adding finance, theft, write-off and mileage records with a PDF download. It publishes llms.txt, copyable AI prompt workflows and a curl-based CLI guide for public facts; its MCP connection, webhooks and app integrations (Zapier, Make, Slack and others) are planned or early access, with no public API or MCP endpoint today.
image: https://carcheck.app/optimized-images/search-landscape-09-026af600507c90da-1983.jpg
layout: provider
modified: '2026-12-16'
name: Car Check
nav: Providers
network: true
overview: 'Car Check is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Vehicle History, Used Cars, United Kingdom, and Consumer.


  Car Check''s developer surface includes documentation, pricing, and 11 more developer resources.'
plans:
- name: Car Check Plans Pricing
  plan_count: 4
  slug: carcheck-app-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 21.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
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
    score: 17.6
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Car Check Domain Security
  slug: carcheck-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carcheck-app
tags:
- Automotive
- Vehicle History
- Used Cars
- United Kingdom
- Consumer
- MCP
website: https://carcheck.app
---
