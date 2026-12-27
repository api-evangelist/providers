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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tappity/plans/tappity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tappity-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tappity/llms/tappity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tappity-llms.txt
- group: agent
  href: https://artifacts.apis.io/tappity/well-known/tappity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tappity-well-known.yml
- group: other
  href: https://artifacts.apis.io/tappity/hosts/tappity-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tappity-hosts.yml
- group: other
  href: https://artifacts.apis.io/tappity/vendors/tappity-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tappity-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tappity/security/tappity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tappity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tappityapp.com
- group: operate
  title: ''
  type: Support
  url: https://www.tappityapp.com/customer-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.tappityapp.com/pages/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://shop.tappityapp.com/products/tappity-digital-plus-12-month-membership
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tappityapp.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tappityapp.com/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/tappityapp
coverage:
  checked: '2026-12-24'
  detail: Tappity publishes no API, docs or developer program; its tappityapp.com SPA answers 200 with the same HTML shell for every path (including /openapi.json and /developers), and the only machine-readable surfaces found (shop.tappityapp.com/api/graphql and /api/mcp) are Shopify's generic Storefront API and Storefront MCP served on Tappity's Shopify store (powered-by Shopify, OAuth authorization server shopify.com), not a Tappity-owned contract.
  evidence:
  - status: 200
    url: https://shop.tappityapp.com/.well-known/oauth-protected-resource
  - status: 200
    url: https://www.tappityapp.com/openapi.json
  - status: 200
    url: https://www.tappityapp.com
  - status: 200
    url: https://www.tappityapp.com/privacy-policy
  - status: 200
    url: https://www.tappityapp.com/terms-of-service
  - status: 200
    url: https://www.tappityapp.com/customer-support
  - status: 200
    url: https://www.tappityapp.com/pages/faq
  - status: 200
    url: https://shop.tappityapp.com/products/tappity-digital-plus-12-month-membership
  - status: 200
    url: https://www.instagram.com/tappityapp
  - status: 200
    url: https://tappityapp.com/science-hero.webp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tappity, Inc. (operating as Tappity Science) is a San Francisco, California based, Y Combinator-backed education company that builds open-and-go K-5 science courses for homeschooling families and after-school enrichment. Its program combines interactive digital lessons led by live-action instructors, grade-level science curriculum and interest-based courses, printed workbooks, and parent guides with progress tracking, delivered on iOS, Android and desktop and purchasable with Education Savings Account funds. Tappity does not publish a public developer API, documentation portal or developer program.
image: https://tappityapp.com/science-hero.webp
layout: provider
modified: '2026-12-24'
name: Tappity
nav: Providers
network: true
overview: 'Tappity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Science, and Homeschooling.


  Tappity''s developer surface includes support, pricing, and 11 more developer resources.'
plans:
- name: Tappity Plans Pricing
  plan_count: 2
  slug: tappity-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 18.4
      score: 9.6
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tappity Domain Security
  slug: tappity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tappity
tags:
- Company
- Education
- EdTech
- Science
- Homeschooling
- Kids
- Curriculum
website: https://www.tappityapp.com
---
