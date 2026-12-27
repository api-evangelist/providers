---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The public WordPress REST API (wp-json) of the Neomorph website at neomorph.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: Neomorph Website (WordPress REST)
  slug: neomorph-com-website-wordpress-rest
artifact_total: 9
common:
- group: company
  title: ''
  type: Website
  url: https://neomorph.com/
- group: company
  title: ''
  type: About
  url: https://neomorph.com/about-us/
- group: other
  title: ''
  type: Platform
  url: https://neomorph.com/platform/
- group: other
  title: ''
  type: Pipeline
  url: https://neomorph.com/pipeline/
- group: other
  title: ''
  type: Publications
  url: https://neomorph.com/publications/
- group: other
  title: ''
  type: PatientResources
  url: https://neomorph.com/patients/
- group: company
  title: ''
  type: News
  url: https://neomorph.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://neomorph.com/feed/
- group: company
  title: ''
  type: Careers
  url: https://neomorph.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://neomorph.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neomorph.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neomorph.com/terms-of-use/
- group: other
  title: ''
  type: CookiePolicy
  url: https://neomorph.com/cookie-policy/
- group: other
  title: ''
  type: Accessibility
  url: https://neomorph.com/accessibility-statement/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neomorph-llc/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/neomorphinc
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/neomorph_stock/
- group: auth
  href: https://artifacts.apis.io/neomorph/authentication/neomorph-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neomorph-authentication.yml
- group: design
  href: https://artifacts.apis.io/neomorph/conventions/neomorph-conventions.yml
  title: ''
  type: Conventions
  url: conventions/neomorph-conventions.yml
- group: design
  href: https://artifacts.apis.io/neomorph/conformance/neomorph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neomorph-conformance.yml
- group: design
  href: https://artifacts.apis.io/neomorph/errors/neomorph-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/neomorph-problem-types.yml
- group: design
  href: https://artifacts.apis.io/neomorph/lifecycle/neomorph-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neomorph-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/neomorph/data-model/neomorph-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neomorph-data-model.yml
- group: operate
  href: https://artifacts.apis.io/neomorph/rate-limits/neomorph-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neomorph-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neomorph/plans/neomorph-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neomorph-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/neomorph/security/neomorph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neomorph-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/neomorph/llms/neomorph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neomorph-llms.txt
- group: agent
  href: https://artifacts.apis.io/neomorph/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/neomorph/terms/neomorph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neomorph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neomorph/privacy/neomorph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neomorph-privacy-policy.yml
created: '2026-08-26'
description: Neomorph, Inc. is a venture-backed, clinical-stage biotechnology company headquartered at 5590 Morehouse Drive in San Diego, California, founded in 2020 to design molecular glue degraders — small molecules that bind an E3 ubiquitin ligase, reshape it into a new "neomorphic" surface, and recruit disease-causing proteins to the proteasome for destruction. The approach targets the roughly 85% of the human proteome considered undruggable by conventional small molecules because it needs no traditional binding pocket. Neomorph's platform reaches beyond cereblon to hundreds of E3 ligases and multiple proprietary degrons, which the company describes as the largest proprietary molecular glue target space in the field. Its lead programme, NEO-811, targets ARNT/HIF-1β in clear cell renal cell carcinoma and entered a Phase 1/2 trial in February 2026; the rest of the pipeline spans undisclosed solid tumors plus partnered oncology/immunology, neurology and cardiometabolic/rare disease targets.
  The company closed a $109 million Series A in December 2020 and a $100 million Series B in April 2026, and runs multi-target discovery collaborations with Novo Nordisk (February 2024), Biogen (October 2024) and AbbVie (January 2025). Philip Chamberlain, DPhil is CEO and Robert J. Hugin was appointed Chairman of the Board in May 2026. Neomorph runs no developer program and publishes no product API, developer portal, API reference, SDK or pricing. The only machine-readable surface reachable without credentials is the WordPress REST content API behind neomorph.com, catalogued here.
image: https://neomorph.com/wp-content/uploads/2026/03/OG-Neomorph.png
layout: provider
modified: '2026-08-26'
name: Neomorph
nav: Providers
network: true
overview: 'Neomorph publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 1 API. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Discovery, and Targeted Protein Degradation.


  Neomorph''s developer surface includes product news, authentication, and 28 more developer resources.'
plans:
- name: Neomorph Plans Pricing
  plan_count: 0
  slug: neomorph-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Neomorph Rate Limits
  slug: neomorph-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 18.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.02
  coverage:
    artifact_dirs: 22
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.7
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/neomorph/neomorph-2026-09-02T150731.png
security:
- kind: authentication
  name: Neomorph Authentication
  slug: neomorph-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Neomorph Domain Security
  slug: neomorph-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: neomorph-map-leadership-and-board
  slug: neomorph-map-leadership-and-board
  url: https://artifacts.apis.io/neomorph/skills/neomorph-map-leadership-and-board.md
- name: neomorph-read-publications
  slug: neomorph-read-publications
  url: https://artifacts.apis.io/neomorph/skills/neomorph-read-publications.md
- name: neomorph-search-the-site
  slug: neomorph-search-the-site
  url: https://artifacts.apis.io/neomorph/skills/neomorph-search-the-site.md
- name: neomorph-track-company-news
  slug: neomorph-track-company-news
  url: https://artifacts.apis.io/neomorph/skills/neomorph-track-company-news.md
slug: neomorph
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Discovery
- Targeted Protein Degradation
- Molecular Glue
- Oncology
- Immunology
- Rare Disease
- Clinical Trials
- Life Sciences
- Content API
website: https://neomorph.com/
---
