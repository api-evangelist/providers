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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Aramya provides a shopping surface but does not publish a public developer API. The llms.txt describes its shopping capabilities for AI assistants.
  name: Aramya Shopping API
  slug: aramya-shopping-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/aramya/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/aramya/well-known/aramya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aramya-well-known.yml
- group: other
  href: https://artifacts.apis.io/aramya/hosts/aramya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aramya-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://aramya.in/login
- group: auth
  href: https://artifacts.apis.io/aramya/security/aramya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aramya-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aramya/llms/aramya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aramya-llms.txt
- group: company
  title: ''
  type: Website
  url: https://aramya.in/
- group: company
  title: ''
  type: Blog
  url: https://aramya.in/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aramya.in/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aramya.in/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://aramya.in/contact-us
- group: commercial
  href: https://artifacts.apis.io/aramya/terms/aramya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aramya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aramya/privacy/aramya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aramya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aramya/eligibility/aramya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aramya-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aramya/data-license/aramya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aramya-data-license.yml
coverage:
  checked: '2026-12-08'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; only human‑readable docs and an llms.txt exist.
  evidence:
  - status: 0
    url: https://api.aramya.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Aramya is a direct-to-consumer (D2C) women's ethnic wear brand from India, operated by DSLR Technologies Pvt. Ltd. and based in Jaipur, Rajasthan. Founded by Ankush Goyal, Aramya sells premium cotton kurtas, kurta sets, bottoms, dresses, co-ord sets, and dupattas with a strong focus on inclusive sizing (XS to 10XL) and affordable, comfortable everyday, office, and occasion wear. The brand runs on a Shopify-based storefront at aramya.in with weekly launches, cash on delivery, and free returns, and has raised multiple rounds (seed, pre-Series A, and an ~INR 80 Cr Series A) co-led by Accel India and Z47 (formerly Matrix Partners India). Aramya is a consumer retail brand and does not publish a public developer API; it does publish an llms.txt describing its shopping surface for AI assistants.
image: https://assets.aramya.in/next-assets/production/images/website_link_banner.png
layout: provider
modified: '2026-09-16'
name: Aramya
nav: Providers
network: true
overview: 'Aramya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fashion, E-Commerce, and Retail.


  Aramya''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 16.0
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aramya/aramya-2026-07-25T201003.png
security:
- kind: domain-security
  name: Aramya Domain Security
  slug: aramya-domain-security
  summary_line: TLSv1.3 · DMARC
slug: aramya
tags:
- Company
- Consumer
- Fashion
- E-Commerce
- Retail
- Apparel
- India
- Direct to Consumer
website: https://aramya.in/
---
