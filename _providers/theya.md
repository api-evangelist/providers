---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/theya/well-known/theya-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theya-help-security.txt
- group: commercial
  href: https://artifacts.apis.io/theya/plans/theya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/theya-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/theya/llms/theya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theya-llms.txt
- group: agent
  href: https://artifacts.apis.io/theya/well-known/theya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theya-well-known.yml
- group: other
  href: https://artifacts.apis.io/theya/hosts/theya-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/theya-hosts.yml
- group: build
  href: https://artifacts.apis.io/theya/integrations/theya-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/theya-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/theya/vendors/theya-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/theya-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.theya.us/en/collections/9552723-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://help.theya.us/
- group: auth
  href: https://artifacts.apis.io/theya/security/theya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.theya.us/
- group: company
  title: ''
  type: Blog
  url: https://blog.theya.us/
- group: start
  title: ''
  type: Login
  url: https://app.theya.us/
- group: operate
  title: ''
  type: Support
  url: https://help.theya.us/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theya.us/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theya.us/legal/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://help.theya.us/en/articles/9401580-theya-pricing-plans
coverage:
  checked: '2026-12-24'
  detail: Theya's solution pages tell wallets and fintechs to "Integrate Theya's API", but the only route to it is the Partner With Us form on theya.us/partnership; no API reference, spec or developer host is published and the help center covers only the consumer and advisor apps.
  evidence:
  - status: 200
    url: https://www.theya.us/solutions/collaborative-custody-as-a-service/wallets
  - status: 200
    url: https://www.theya.us/partnership
  - status: 200
    url: https://help.theya.us/llms.txt
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: Theya Inc. is a Y Combinator-backed bitcoin custody company offering collaborative multisig vaults for individuals, families, financial advisors and businesses. Its iOS and web app pairs mobile keys with hardware wallets (Coldcard, Trezor, Ledger, Foundation Passport) and Theya-held recovery keys, with inheritance planning and treasury tooling. Theya markets integration APIs to wallets, fintechs and lenders through its partnership program, but publishes no public API documentation.
image: https://framerusercontent.com/images/vLJyUPIZI2DflbmI13JcNYaEHw.png
layout: provider
modified: '2026-12-24'
name: Theya
nav: Providers
network: true
overview: 'Theya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bitcoin, Bitcoin Custody, Multisig, Self-Custody, and Wallets.


  Theya''s developer surface includes getting-started guide, documentation, engineering blog, support, pricing, and 12 more developer resources.'
plans:
- name: Theya Plans Pricing
  plan_count: 1
  slug: theya-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Theya Rate Limits
  slug: theya-rate-limits
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 24.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Theya Domain Security
  slug: theya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theya
tags:
- Bitcoin
- Bitcoin Custody
- Multisig
- Self-Custody
- Wallets
- Financial Advisors
- Treasury
- Fintech
website: https://www.theya.us/
---
