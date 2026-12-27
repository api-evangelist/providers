---
access_model:
  confidence: medium
  label: Free — U.S. government content API, no key, no account, no published plans
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probe
  - plans
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ginnie Mae's security- and loan-level disclosure for its mortgage-backed securities — daily, weekly, monthly and factor files covering single-family MBS, HMBS, Multifamily, REMIC and Platinum, plus th
  name: Ginnie Mae Disclosure Data
  slug: ginnie-mae
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 4
  description: The Block Content API from Ginnie Mae — 4 operation(s) for block content.
  name: Ginnie Mae Block Content API
  slug: ginnie-mae-block-content-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Disclosure API from Ginnie Mae — 1 operation(s) for disclosure.
  name: Ginnie Mae Disclosure API
  slug: ginnie-mae-disclosure-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Discovery API from Ginnie Mae — 2 operation(s) for discovery.
  name: Ginnie Mae Discovery API
  slug: ginnie-mae-discovery-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 12
  description: The Entity Subqueue API from Ginnie Mae — 12 operation(s) for entity subqueue.
  name: Ginnie Mae Entity Subqueue API
  slug: ginnie-mae-entity-subqueue-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 2
  description: The FAQ API from Ginnie Mae — 3 operation(s) for faq.
  name: Ginnie Mae FAQ API
  slug: ginnie-mae-faq-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 2
  description: The File API from Ginnie Mae — 2 operation(s) for file.
  name: Ginnie Mae File API
  slug: ginnie-mae-file-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 18
  description: The Media API from Ginnie Mae — 18 operation(s) for media.
  name: Ginnie Mae Media API
  slug: ginnie-mae-media-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 2
  description: The Menu API from Ginnie Mae — 2 operation(s) for menu.
  name: Ginnie Mae Menu API
  slug: ginnie-mae-menu-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Menu Link Content API from Ginnie Mae — 2 operation(s) for menu link content.
  name: Ginnie Mae Menu Link Content API
  slug: ginnie-mae-menu-link-content-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Newsroom API from Ginnie Mae — 1 operation(s) for newsroom.
  name: Ginnie Mae Newsroom API
  slug: ginnie-mae-newsroom-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 36
  description: The Node API from Ginnie Mae — 36 operation(s) for node.
  name: Ginnie Mae Node API
  slug: ginnie-mae-node-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 47
  description: The Paragraph API from Ginnie Mae — 48 operation(s) for paragraph.
  name: Ginnie Mae Paragraph API
  slug: ginnie-mae-paragraph-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Search API from Ginnie Mae — 1 operation(s) for search.
  name: Ginnie Mae Search API
  slug: ginnie-mae-search-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Site Content API from Ginnie Mae — 3 operation(s) for site content.
  name: Ginnie Mae Site Content API
  slug: ginnie-mae-site-content-api
- baseURL: https://www.ginniemae.gov/disclosure-api/api
  baseurl_source: declared
  conformant_ops: 12
  description: The Taxonomy Term API from Ginnie Mae — 12 operation(s) for taxonomy term.
  name: Ginnie Mae Taxonomy Term API
  slug: ginnie-mae-taxonomy-term-api
artifact_total: 25
common:
- group: operate
  href: https://artifacts.apis.io/ginnie-mae/rate-limits/ginnie-mae-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ginnie-mae-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ginnie-mae/finops/ginnie-mae-finops.yml
  title: ''
  type: FinOps
  url: finops/ginnie-mae-finops.yml
- group: other
  href: https://artifacts.apis.io/ginnie-mae/overlays/ginnie-mae-content-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ginnie-mae-content-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ginniemae.gov/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ginnie-mae
- group: company
  title: ''
  type: Blog
  url: https://www.ginniemae.gov/newsroom/research-insights/haps-blog
- group: operate
  title: ''
  type: Support
  url: https://www.ginniemae.gov/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.ginniemae.gov/disclosure/create-account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ginniemae.gov/site-policies/site-policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ginniemae.gov/site-policies/site-policies/disclaimer
- group: auth
  title: ''
  type: Security
  url: https://www.ginniemae.gov/site-policies/ginnie-mae-vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/ginnie-mae/security/ginnie-mae-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ginnie-mae-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ginnie-mae/security/ginnie-mae-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ginnie-mae-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ginnie-mae/lifecycle/ginnie-mae-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ginnie-mae-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/ginnie-mae/plans/ginnie-mae-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ginnie-mae-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ginnie-mae/llms/ginnie-mae-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ginnie-mae-llms.txt
- group: agent
  href: https://artifacts.apis.io/ginnie-mae/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ginnie-mae/packages/ginnie-mae-packages.yml
  title: ''
  type: Packages
  url: packages/ginnie-mae-packages.yml
- group: commercial
  href: https://artifacts.apis.io/ginnie-mae/terms/ginnie-mae-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ginnie-mae-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ginnie-mae/privacy/ginnie-mae-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ginnie-mae-privacy-policy.yml
created: '2024-12-03'
description: The Government National Mortgage Association (Ginnie Mae) is a government corporation within the U.S. Department of Housing and Urban Development (HUD), established in 1968 following the privatization of Fannie Mae. Its mission is to expand mortgage funding insured or guaranteed by federal agencies. By providing a full-faith-and-credit guarantee on securities backed by these mortgages, Ginnie Mae reduces investor risk and broadens the market for mortgage-backed securities. Ginnie Mae runs no developer program and publishes no API documentation, but ginniemae.gov is a decoupled Drupal 10 site whose public, unauthenticated JSON:API 1.0 surface at https://www.ginniemae.gov/api/v1/ is reachable by anyone — the FAQ, glossary, press releases, All Participant Memoranda, bulletins and document library the website is built from. MBS disclosure data is distributed separately as bulk files behind a free account, and issuer systems sit behind MyGinnieMae SSO.
finops:
- has_sources: false
  method: generated
  name: Ginnie Mae Finops
  primary_unit: request
  service_category: API
  slug: ginnie-mae-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ginnie-mae.png
layout: provider
modified: '2026-09-12'
name: Ginnie Mae
nav: Providers
network: true
overview: 'Ginnie Mae publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Block Content API, Disclosure API, Discovery API, and 13 more. Tagged areas include Federal Government, Housing, Mortgage, Mortgage-Backed Securities, and Open Data.


  The Ginnie Mae catalog on APIs.io includes 1 Spectral governance ruleset.


  Ginnie Mae''s developer surface includes engineering blog, support, signup flow, and 17 more developer resources.'
plans:
- name: Ginnie Mae Plans Pricing
  plan_count: 0
  slug: ginnie-mae-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Ginnie Mae Rate Limits
  slug: ginnie-mae-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Ginnie Mae API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 10
  slug: ginnie-mae-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 13.3
      score: 25.7
      weight: 0.15
    base: 33.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.52
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 31.8
    contract_quality: 57.7
    developer_ergonomics: 32.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 35.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ginnie-mae/ginnie-mae-2026-06-20T181827.png
security:
- kind: authentication
  name: Ginnie Mae Authentication
  slug: ginnie-mae-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ginnie Mae Domain Security
  slug: ginnie-mae-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ginnie Mae Vulnerability Disclosure
  slug: ginnie-mae-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 2
skills:
- name: ginnie-mae-answer-from-official-sources
  slug: ginnie-mae-answer-from-official-sources
  url: https://artifacts.apis.io/ginnie-mae/skills/ginnie-mae-answer-from-official-sources.md
- name: ginnie-mae-navigate-disclosure-data
  slug: ginnie-mae-navigate-disclosure-data
  url: https://artifacts.apis.io/ginnie-mae/skills/ginnie-mae-navigate-disclosure-data.md
slug: ginnie-mae
tags:
- Federal Government
- Housing
- Mortgage
- Mortgage-Backed Securities
- Open Data
- Content
- JSON:API
website: https://www.ginniemae.gov/
---
