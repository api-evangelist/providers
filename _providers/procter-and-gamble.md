---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Procter & Gamble Agentic Access
  operation_count: 3
  slug: procter-and-gamble-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://developer.pg.com
  baseurl_source: declared
  description: Manage and track orders.
  name: Procter & Gamble Orders API
  slug: procter-and-gamble-orders-api
- baseURL: https://developer.pg.com
  baseurl_source: declared
  description: Access P&G product catalog and data.
  name: Procter & Gamble Products API
  slug: procter-and-gamble-products-api
- baseURL: https://developer.pg.com
  baseurl_source: declared
  description: Integration with P&G supply chain operations.
  name: Procter & Gamble Supply Chain API
  slug: procter-and-gamble-supply-chain-api
artifact_total: 15
collections:
- collection_type: open
  name: Procter & Gamble API Marketplace
  slug: open-procter-and-gamble-api-marketplace
- collection_type: open
  name: Procter & Gamble API Marketplace Orders API
  slug: open-procter-and-gamble-orders-api
- collection_type: open
  name: Procter & Gamble API Marketplace Orders Products API
  slug: open-procter-and-gamble-products-api
- collection_type: open
  name: Procter & Gamble API Marketplace Orders Supply Chain API
  slug: open-procter-and-gamble-supply-chain-api
common:
- group: design
  href: https://artifacts.apis.io/procter-and-gamble/rules/procter-and-gamble-rules.yml
  title: ''
  type: Spectral
  url: rules/procter-and-gamble-rules.yml
- group: design
  href: https://artifacts.apis.io/procter-and-gamble/vocabulary/procter-and-gamble-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/procter-and-gamble-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/security/procter-and-gamble-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/procter-and-gamble-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/procter-and-gamble/conformance/procter-and-gamble-conformance.yml
  title: ''
  type: Conformance
  url: conformance/procter-and-gamble-conformance.yml
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/well-known/procter-and-gamble-termsandconditions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/procter-and-gamble-termsandconditions-security.txt
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/well-known/procter-and-gamble-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/procter-and-gamble-security.txt
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/well-known/procter-and-gamble-privacypolicy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/procter-and-gamble-privacypolicy-security.txt
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/well-known/procter-and-gamble-preferencecenter-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/procter-and-gamble-preferencecenter-security.txt
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/well-known/procter-and-gamble-accessibility-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/procter-and-gamble-accessibility-security.txt
- group: agent
  href: https://artifacts.apis.io/procter-and-gamble/well-known/procter-and-gamble-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/procter-and-gamble-well-known.yml
- group: other
  href: https://artifacts.apis.io/procter-and-gamble/hosts/procter-and-gamble-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/procter-and-gamble-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://us.pg.com/newsroom/
- group: commercial
  href: https://artifacts.apis.io/procter-and-gamble/plans/procter-and-gamble-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/procter-and-gamble-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/procter-and-gamble/rate-limits/procter-and-gamble-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/procter-and-gamble-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/procter-and-gamble/finops/procter-and-gamble-finops.yml
  title: ''
  type: FinOps
  url: finops/procter-and-gamble-finops.yml
- group: other
  href: https://artifacts.apis.io/procter-and-gamble/capabilities/procter-and-gamble-capability-edges.yml
  title: Procter & Gamble Business Capability Map
  type: X-CapabilityMap
  url: capabilities/procter-and-gamble-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/procter-and-gamble/agentic-access/procter-and-gamble-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/procter-and-gamble-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/security/procter-and-gamble-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/procter-and-gamble-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/security/procter-and-gamble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/procter-and-gamble-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/procter-and-gamble/authentication/procter-and-gamble-authentication.yml
  title: ''
  type: Authentication
  url: authentication/procter-and-gamble-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/procter-gamble
- group: company
  title: ''
  type: Website
  url: https://us.pg.com/
coverage:
  checked: '2026-12-22'
  detail: API endpoints redirect to an identity provider login page, preventing unauthenticated access.
  evidence:
  - status: 301
    url: https://developer.pg.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-03-21'
description: Procter & Gamble (P&G) is a global leader in consumer goods, offering a broad portfolio of trusted brands across beauty, grooming, health care, fabric and home care, as well as baby, feminine, and family care. The company runs an API Marketplace at developer.pg.com, giving partners, suppliers, and developers programmatic access to its supply chain, product data, and business operations. The corporate website (us.pg.com) details its brands, sustainability initiatives, governance, investor relations, and community impact, reflecting P&G's commitment to innovation, responsible sourcing, and consumer safety.
finops:
- has_sources: true
  method: generated
  name: Procter & Gamble Finops
  primary_unit: ''
  service_category: Consumer Goods
  slug: procter-and-gamble-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/procter-and-gamble.png
layout: provider
modified: '2026-05-19'
name: Procter & Gamble
nav: Providers
network: true
overview: 'Procter & Gamble publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Orders API, Products API, and Supply Chain API. Tagged areas include Consumer Goods, Manufacturing, Retail, Supply Chain, and Fortune 100.


  The Procter & Gamble catalog on APIs.io includes 1 Spectral governance ruleset.


  Procter & Gamble''s developer surface includes authentication and 21 more developer resources.'
plans:
- name: Procter & Gamble Plans Pricing
  plan_count: 1
  slug: procter-and-gamble-plans-pricing
press:
- date: ''
  title: How P&G Transforms Business Through Technology
  url: https://us.pg.com/blogs/innovation-at-scale-transforming-business-through-technology/
- date: ''
  title: How Procter & Gamble Uses AI to Unlock New Insights ...
  url: https://sloanreview.mit.edu/article/how-procter-gamble-uses-ai-to-unlock-new-insights-from-data/
- date: ''
  title: 'Procter & Gamble Uses AI Agents: 10 Ways to ...'
  url: https://www.klover.ai/procter-gamble-uses-ai-agents-10-ways-to-use-ai-in-depth-analysis-2025/
- date: ''
  title: Google Cloud Helps Power More Personalized Experience ...
  url: https://www.googlecloudpresscorner.com/2020-07-14-Google-Cloud-Helps-Power-More-Personalized-Experience-for-Procter-Gamble-Consumers
- date: ''
  title: How Procter & Gamble is Leveraging AI to Democratize ...
  url: https://www.youtube.com/watch?v=DjxguIe1tqc
random_paper: 20
rate_limits:
- limit_count: 1
  name: Procter & Gamble Rate Limits
  slug: procter-and-gamble-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Procter & Gamble API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: procter-and-gamble-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    base: 30.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.95
  coverage:
    artifact_dirs: 25
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.9
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 20.9
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 29.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/procter-and-gamble/procter-and-gamble-2026-06-20T192133.png
security:
- kind: authentication
  name: Procter & Gamble Authentication
  slug: procter-and-gamble-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Procter & Gamble Domain Security
  slug: procter-and-gamble-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Procter & Gamble Vulnerability Disclosure
  slug: procter-and-gamble-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: procter-and-gamble
tags:
- Consumer Goods
- Manufacturing
- Retail
- Supply Chain
- Fortune 100
- Consumer Packaged Goods
website: https://us.pg.com/
---
