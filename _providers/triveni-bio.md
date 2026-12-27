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
- group: auth
  href: https://artifacts.apis.io/triveni-bio/security/triveni-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triveni-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triveni.bio/
- group: company
  title: ''
  type: About
  url: https://triveni.bio/about/
- group: company
  title: ''
  type: Blog
  url: https://triveni.bio/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://triveni.bio/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triveni.bio/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triveni.bio/terms-and-conditions/
- group: company
  title: ''
  type: Careers
  url: https://triveni.bio/about#careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triveni-bio
- group: operate
  title: ''
  type: Contact
  url: https://triveni.bio/contact/
- group: other
  title: ''
  type: Email
  url: mailto:info@triveni.bio
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/triveni-bio_stock/
- group: agent
  href: https://artifacts.apis.io/triveni-bio/llms/triveni-bio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/triveni-bio-llms.txt
- group: other
  href: https://artifacts.apis.io/triveni-bio/privacy/triveni-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/triveni-bio-privacy-policy.yml
coverage:
  checked: '2026-08-05'
  detail: Triveni Bio is a clinical-stage antibody therapeutics developer whose entire public site is seven WordPress pages (home, about, science, pipeline, news, contact, legal) with no developer, technology, or partner-integration section at all; every API-host, docs-host and /.well-known/ probe 404'd and no api./developer./docs. subdomain resolves.
  evidence:
  - status: 200
    url: https://triveni.bio/page-sitemap.xml
  - status: 404
    url: https://triveni.bio/developers
  - status: 404
    url: https://triveni.bio/openapi.json
  - status: 404
    url: https://triveni.bio/.well-known/agent-card.json
  - status: 404
    url: https://triveni.bio/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Triveni Bio is a clinical-stage biotechnology company developing first-in-class antibody therapeutics for immunological and inflammatory (I&I) disorders, built on a genetics-informed approach to target discovery combined with advanced antibody engineering. Its lead program TRIV-509 is a dual-specific monoclonal antibody against kallikreins 5 and 7 (KLK5/7) for moderate-to-severe atopic dermatitis, addressing barrier dysfunction, inflammation and itch; TRIV-573 is a half-life-extended, second-generation bispecific that pairs the KLK5/7 mechanism with anti-interleukin-13 (IL-13) and entered Phase 1 in 2026. The pipeline also includes an antibody inhibitor of trypsin 1 and 2 for hereditary pancreatitis driven by PRSS1 mutations. The company launched with a $92M Series A, raised a $115M Series B, and closed a $65M Series C in June 2026, and was named a Fierce 15 biotech of 2025. Triveni Bio is a therapeutics developer, not a software vendor: it publishes no public API, developer
  portal, SDK or machine-readable specification.'
image: https://triveni.bio/wp-content/uploads/2025/09/cropped-triveni-icon-1-192x192.png
layout: provider
modified: '2026-08-05'
name: Triveni Bio
nav: Providers
network: true
overview: 'Triveni Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Pharmaceuticals, and Therapeutics.


  Triveni Bio''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 9.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.76
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/triveni-bio/triveni-bio-2026-09-02T164307.png
security:
- kind: domain-security
  name: Triveni Bio Domain Security
  slug: triveni-bio-domain-security
  summary_line: TLSv1.3
slug: triveni-bio
tags:
- Company
- Biotechnology
- Life Sciences
- Pharmaceuticals
- Therapeutics
- Antibodies
- Immunology
- Drug Development
- Clinical Trials
- Healthcare
website: https://triveni.bio/
---
