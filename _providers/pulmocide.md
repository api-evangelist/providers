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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pulmocide/llms/pulmocide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pulmocide-llms.txt
- group: auth
  href: https://artifacts.apis.io/pulmocide/security/pulmocide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pulmocide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pulmocide.com/
- group: company
  title: ''
  type: About
  url: https://pulmocide.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://pulmocide.com/contact/
- group: company
  title: ''
  type: News
  url: https://pulmocide.com/in-the-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://pulmocide.com/feed/
- group: company
  title: ''
  type: Investors
  url: https://pulmocide.com/investors-and-partners/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pulmocide.com/privacy-notice/
- group: other
  title: ''
  type: CookiePolicy
  url: https://pulmocide.com/cookie-policy/
- group: other
  title: ''
  type: Accessibility
  url: https://pulmocide.com/accessibility/
coverage:
  checked: '2026-08-26'
  detail: Pulmocide Ltd. is a clinical-stage biopharmaceutical company whose product is an inhaled antifungal drug (opelconazole), not software; its only web property is a twelve-page WordPress marketing site with no developer section, and every contract-discovery path on pulmocide.com (/openapi.json, /graphql, /llms.txt, every /.well-known/*) returned 404 while the site's stock WordPress /wp-json/ discovery root is default CMS plumbing rather than an API the company ships.
  evidence:
  - status: 404
    url: https://pulmocide.com/openapi.json
  - status: 404
    url: https://pulmocide.com/graphql
  - status: 404
    url: https://pulmocide.com/llms.txt
  - status: 404
    url: https://pulmocide.com/.well-known/agent-card.json
  - status: 200
    url: https://pulmocide.com/wp-json/
  - status: 404
    url: https://github.com/pulmocide
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Pulmocide Ltd. is a privately held, clinical-stage biopharmaceutical company headquartered at 44 Southampton Buildings in London, United Kingdom, with a US entity (Pulmocide Inc.) in Boston, Massachusetts. It develops novel inhaled medicines for pulmonary aspergillosis and other difficult-to-treat respiratory diseases, delivering drug directly to the site of infection in the lung to achieve high local exposure with low systemic exposure. Its lead asset is opelconazole (formerly PC945), an inhaled triazole antifungal active against Aspergillus that has received US FDA Orphan Drug, Fast Track and Qualified Infectious Disease Product designations; the company reported Phase 2 OPERA-S safety results in 2024 and announced termination of the Phase 3 OPERA-T study in 2025. Pulmocide is a drug developer, not a software or platform company: it publishes no developer program, no public API, no SDKs and no machine-readable API contract of any kind. This profile therefore records identity,
  corporate web properties and probed absence rather than API artifacts.'
image: https://pulmocide.com/wp-content/uploads/2023/08/PULM_OG_Facebook.png
layout: provider
modified: '2026-08-26'
name: Pulmocide
nav: Providers
network: true
overview: 'Pulmocide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Clinical Trials.


  Pulmocide''s developer surface includes product news and 10 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.18
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pulmocide/pulmocide-2026-09-02T152318.png
security:
- kind: domain-security
  name: Pulmocide Domain Security
  slug: pulmocide-domain-security
  summary_line: no transport/DNS hardening detected
slug: pulmocide
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Clinical Trials
- Respiratory
- Antifungal
- Drug Development
- Healthcare
- United Kingdom
website: https://pulmocide.com/
---
