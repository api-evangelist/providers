---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
- group: auth
  href: https://artifacts.apis.io/absurd/security/absurd-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/absurd-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/absurd/hosts/absurd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/absurd-hosts.yml
- group: build
  href: https://artifacts.apis.io/absurd/integrations/absurd-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/absurd-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/absurd/vendors/absurd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/absurd-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://absurd.com/terms
- group: operate
  title: ''
  type: Support
  url: https://absurd.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://absurd.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://absurd.com/pricing
- group: start
  title: ''
  type: Login
  url: https://absurd.com/login
- group: auth
  href: https://artifacts.apis.io/absurd/security/absurd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/absurd-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/absurd/plans/absurd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/absurd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/absurd/rate-limits/absurd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/absurd-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/absurd/security/absurd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/absurd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://absurd.com/
- group: other
  title: ''
  type: Portfolio
  url: https://absurd.com/portfolio
- group: company
  title: ''
  type: Careers
  url: https://absurd.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://absurd.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/absurd/
- group: other
  title: ''
  type: X
  url: https://x.com/withabsurd
- group: agent
  href: https://artifacts.apis.io/absurd/llms/absurd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/absurd-llms.txt
coverage:
  checked: '2026-08-12'
  detail: 'Absurd sells managed AI ad production through a four-route marketing site and a contact form, so full STEP 0b contract discovery across all four of its live hosts found no machine-readable contract: api.absurd.com is a real FastAPI backend (/health returns {"status":"healthy"}) but its /openapi.json, /docs and /redoc routes are disabled and return JSON 404s, and absurd.com answers every /.well-known/* path with a soft-200 single-page-app shell rather than a document.'
  evidence:
  - status: 200
    url: https://api.absurd.com/health
  - status: 404
    url: https://api.absurd.com/openapi.json
  - status: 404
    url: https://api.absurd.com/docs
  - status: 404
    url: https://api.absurd.com/.well-known/agent-card.json
  - status: 401
    url: https://lp.absurd.com/rest/v1/
  - status: 200
    url: https://absurd.com/sitemap.xml
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Absurd is an AI video creation platform positioning itself as "the Creative OS for AI video." It uses autonomous AI agents to handle scripting, scene planning, and video generation, letting companies produce brand and performance advertisements at scale in roughly 72 hours instead of weeks. Based in Los Angeles and part of Y Combinator''s Fall 2025 batch, Absurd works with brands such as Hims, Kalshi, Replit, Brex, Whop, and Reforge, with some of its generated videos reaching over a million organic views. The company runs a managed, sales-led production motion rather than a self-serve platform: its published sitemap declares exactly four routes (home, portfolio, careers, contact), and it ships no pricing page, no blog, no developer portal, no documentation, no SDKs, and no GitHub organization. Three Absurd-controlled hosts are live but none is a developer surface — app.absurd.com is the gated customer application, api.absurd.com is its private FastAPI backend with schema and
  docs routes disabled, and lp.absurd.com is a key-gated Supabase project serving the landing page. This entry was enriched from public web sources and live unauthenticated probes, and will be upgraded if a developer surface appears.'
image: https://absurd.com/logo.jpeg
layout: provider
modified: '2026-08-12'
name: Absurd
nav: Providers
network: true
overview: 'Absurd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Video, and Advertising.


  Absurd''s developer surface includes support, pricing, and 18 more developer resources.'
plans:
- name: Absurd Plans Pricing
  plan_count: 2
  slug: absurd-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Absurd Rate Limits
  slug: absurd-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 17.9
      score: 21.4
      weight: 0.15
    base: 18.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 18.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/absurd/absurd-2026-07-25T181425.png
security:
- kind: domain-security
  name: Absurd Domain Security
  slug: absurd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Absurd Vulnerability Disclosure
  slug: absurd-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: absurd
tags:
- Company
- Artificial Intelligence
- Generative AI
- Video
- Advertising
- Marketing
- Media
- Creative
website: https://absurd.com/
---
