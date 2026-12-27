---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A live, remotely-callable Model Context Protocol server for Wyatt's Dr.FORHAIR direct-to-consumer storefront. Six tools cover catalog search, product detail, checkout-URL creation, customer order hist
  name: Dr.FORHAIR Storefront MCP Server
  slug: drforhair-storefront-mcp-server
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/wyatt/security/wyatt-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wyatt-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wyatt/security/wyatt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wyatt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wyattcorp.com/
- group: agent
  href: https://artifacts.apis.io/wyatt/well-known/wyatt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wyatt-well-known.yml
- group: design
  href: https://artifacts.apis.io/wyatt/conformance/wyatt-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wyatt-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wyatt/llms/wyatt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wyatt-llms.txt
- group: build
  href: https://artifacts.apis.io/wyatt/packages/wyatt-packages.yml
  title: ''
  type: Packages
  url: packages/wyatt-packages.yml
- group: commercial
  href: https://artifacts.apis.io/wyatt/plans/wyatt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wyatt-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wyatt/rate-limits/wyatt-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wyatt-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wyatt/lifecycle/wyatt-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wyatt-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/wyatt/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drforhair.co.kr/member/agreement.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drforhair.co.kr/member/privacy.html
- group: start
  title: ''
  type: SignUp
  url: https://drforhair.co.kr/member/join.html
- group: operate
  title: ''
  type: Support
  url: https://drforhair.co.kr/shopinfo/guide.html
- group: commercial
  href: https://artifacts.apis.io/wyatt/terms/wyatt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wyatt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wyatt/privacy/wyatt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wyatt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wyatt/eligibility/wyatt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wyatt-eligibility.yml
created: '2026-09-04'
description: 'Wyatt Corp. (주식회사 와이어트) is a South Korean beauty and personal-care company headquartered in Gangnam, Seoul. It owns and operates the Dr.FORHAIR scalp and hair-care brand — ranked first in the Korea Consumer Satisfaction Index shampoo category for twelve consecutive years — alongside the UNOVE and Tangle Angel brands, and it built and operated Kakao Hair Shop, the salon-booking service inside KakaoTalk. Wyatt is a consumer-products company rather than a software vendor: it publishes no developer portal, no public API program and no OpenAPI. Its only machine-readable, agent-callable surface is the Model Context Protocol endpoint attached to its Dr.FORHAIR direct-to-consumer storefront, which is operated on its behalf by the Cafe24 commerce platform and advertised from Wyatt''s own domain via RFC 9728 protected-resource metadata.'
image: https://drforhair.co.kr/web/upload/share-image-1-2b0d3336e497f1cc904d314e5eed16c8.png
layout: provider
mcp_servers:
- description: Remote MCP server at drforhair2024.cafe24api.com requiring OAuth; 6 tools listed.
  name: Dr.FORHAIR Storefront MCP Server
  slug: dr-forhair-storefront-mcp-server
modified: '2026-09-04'
name: Wyatt
nav: Providers
network: true
overview: 'Wyatt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Personal Care, Hair Care, and Consumer Products.


  Wyatt''s developer surface includes signup flow, support, and 16 more developer resources.'
plans:
- name: Wyatt Plans Pricing
  plan_count: 0
  slug: wyatt-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Wyatt Rate Limits
  slug: wyatt-rate-limits
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.64
      facet: regulatory
      mean: 15.1
      score: 39.4
      weight: 0.15
    base: 22.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 2.2
    developer_ergonomics: 18.0
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 26.4
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wyatt/wyatt-2026-10-11T194620.png
security:
- kind: authentication
  name: Wyatt Authentication
  slug: wyatt-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Wyatt Domain Security
  slug: wyatt-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wyatt Vulnerability Disclosure
  slug: wyatt-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 2
skills:
- name: wyatt-order-management
  slug: wyatt-order-management
  url: https://artifacts.apis.io/wyatt/skills/wyatt-order-management.md
- name: wyatt-storefront-shopping
  slug: wyatt-storefront-shopping
  url: https://artifacts.apis.io/wyatt/skills/wyatt-storefront-shopping.md
slug: wyatt
tags:
- Company
- Beauty
- Personal Care
- Hair Care
- Consumer Products
- E-Commerce
- Retail
- Agentic Commerce
- MCP
- South Korea
website: https://wyattcorp.com/
---
