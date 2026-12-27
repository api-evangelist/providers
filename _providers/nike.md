---
access_model:
  confidence: low
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nike provides APIs for product catalog access, inventory, store locations, and e-commerce integration. The platform supports partners and developers building experiences around Nike products.
  name: Nike Developer API
  slug: nike-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/nike/well-known/nike-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nike-well-known.yml
- group: other
  href: https://artifacts.apis.io/nike/hosts/nike-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nike-hosts.yml
- group: build
  href: https://artifacts.apis.io/nike/integrations/nike-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nike-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nike/vendors/nike-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nike-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.nike.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.nike.com/register
- group: company
  title: ''
  type: Newsroom
  url: https://about.nike.com/en/newsroom
- group: commercial
  href: https://artifacts.apis.io/nike/plans/nike-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nike-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nike/rate-limits/nike-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nike-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nike/finops/nike-finops.yml
  title: ''
  type: FinOps
  url: finops/nike-finops.yml
- group: company
  title: ''
  type: Website
  url: https://nike.com
- group: auth
  href: https://artifacts.apis.io/nike/security/nike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nike-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://about.nike.com/en/newsroom
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI or other machine-readable contract found; attempts to fetch common spec URLs returned 503 errors.
  evidence:
  - status: 503
    url: https://api.nike.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
description: Nike, Inc. is a global leader in athletic footwear, apparel, equipment and services, designing, developing, and marketing products under the Nike, Jordan, and Converse brands. The company operates worldwide, with headquarters in Beaverton, Oregon, and regional offices across Europe and Asia. Nike’s mission is to bring inspiration and innovation to every athlete, emphasizing sustainability, digital experiences, and community engagement. Its extensive product portfolio includes performance shoes, sportswear, casual apparel, and accessories, supported by a robust e‑commerce platform and developer APIs for catalog, inventory, store locations, and personalized experiences.
finops:
- has_sources: true
  method: generated
  name: Nike Finops
  primary_unit: ''
  service_category: Retail + E-Commerce
  slug: nike-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nike.png
layout: provider
modified: '2026-09-16'
name: Nike
nav: Providers
network: true
overview: 'Nike is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Fashion, Apparel, Footwear, and Sportswear.


  Nike''s developer surface includes support, signup flow, engineering blog, and 10 more developer resources.'
plans:
- name: Nike Plans Pricing
  plan_count: 1
  slug: nike-plans-pricing
press:
- date: ''
  title: Nike Unveils Project Amplify, the World's First Powered ...
  url: https://about.nike.com/en/newsroom/releases/nike-project-amplify-official-images
- date: ''
  title: 'Nike on Instagram: "There is no finish line when it comes to ...'
  url: https://www.instagram.com/reel/DQJxDm9joWp/?hl=en
- date: ''
  title: Nike uses AI for personalized retail, boosts digital sales
  url: https://www.linkedin.com/posts/adrian-pearson-jr-474089239_nike-ai-retailinnovation-activity-7380664867831283713-Hh9H
- date: ''
  title: Nike Debuts its First Neuroscience-Based Footwear to ...
  url: https://about.nike.com/en/newsroom/releases/nike-mind-001-mind-002-official-images
- date: ''
  title: Nike Creates New Innovation Engine to Power Athletes ...
  url: https://about.nike.com/en/newsroom/releases/nike-new-innovation-engine-announcement
random_paper: 23
rate_limits:
- limit_count: 1
  name: Nike Rate Limits
  slug: nike-rate-limits
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 13.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.02
  coverage:
    artifact_dirs: 16
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.1
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nike/nike-2026-06-20T190340.png
security:
- kind: domain-security
  name: Nike Domain Security
  slug: nike-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nike
tags:
- Fortune 500
- Fashion
- Apparel
- Footwear
- Sportswear
- Sporting Goods
website: https://nike.com
---
