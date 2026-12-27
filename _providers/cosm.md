---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/cosm/plans/cosm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cosm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cosm/rate-limits/cosm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cosm-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/cosm/security/cosm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cosm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cosm.com/
- group: company
  title: ''
  type: About
  url: https://www.cosm.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.cosm.com/news
- group: operate
  title: ''
  type: Support
  url: https://help.cosm.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cosm.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cosm.com/legal/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://www.cosm.com/careers
- group: other
  title: ''
  type: TechnologySite
  url: https://tech.cosm.com/
- group: start
  title: ''
  type: PartnerPortal
  url: https://partners.cosm.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/experiencecosm/
- group: other
  title: ''
  type: X
  url: https://x.com/experiencecosm
- group: agent
  href: https://artifacts.apis.io/cosm/well-known/cosm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cosm-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cosm/llms/cosm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cosm-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cosm/terms/cosm-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cosm-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cosm/privacy/cosm-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cosm-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cosm/eligibility/cosm-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cosm-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cosm/ai-preferences/cosm-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cosm-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cosm/data-license/cosm-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cosm-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: Cosm markets exactly one API — Digistar's, advertised on tech.cosm.com as "the most fully featured API across the planetarium industry" — and its only documentation link, the Access Portal at support.es.com (TLS certificate expired, http meta-refresh), lands on a Salesforce Experience Cloud login at partners.cosm.com where every path but OIDC discovery answers 401.
  evidence:
  - status: 200
    url: https://tech.cosm.com/products/digistar-projection-system/digistar
  - status: 200
    url: https://support.es.com/
  - status: 301
    url: https://partners.cosm.com/
  - status: 401
    url: https://partners.cosm.com/openapi.json
  - status: 404
    url: https://www.cosm.com/llms.txt
  reason: partner-login
  state: gated
created: '2026-08-11'
description: 'Cosm is a Los Angeles-based immersive technology, media and entertainment company formed in 2020 from the merger of LiveLike VR (now Cosm Immersive) and C360, followed by the acquisition of planetarium pioneers Evans & Sutherland and Spitz. It operates three lines: Cosm Tech (the CX System LED dome, Digistar planetarium software, and end-to-end immersive display systems sold to planetariums, museums and attractions), Cosm Media (immersive content production and licensing through Cosm Studios) and Cosm Venues (the "Shared Reality" experiential venues in Los Angeles and Dallas, with Atlanta, Detroit and Cleveland following). Cosm sells and operates systems and venues rather than a developer platform: it publishes no public API, SDK, developer portal or machine-readable specification. The one API it markets — the Digistar scripting/automation interface, advertised as "the most fully featured API across the planetarium industry" — is documented only inside the customer support
  portal at partners.cosm.com, which requires a login.'
image: https://prod.cosm-cdn.io/cosmdotcom/content_pages/cosm/cosm-we-power-immersive-experiences-around-the-world.webp
layout: provider
modified: '2026-08-11'
name: Cosm
nav: Providers
network: true
overview: 'Cosm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Immersive Experiences, Entertainment, Media, and Sports.


  Cosm''s developer surface includes engineering blog, support, and 19 more developer resources.'
plans:
- name: Cosm Plans Pricing
  plan_count: 0
  slug: cosm-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Cosm Rate Limits
  slug: cosm-rate-limits
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cosm/cosm-2026-09-02T145155.png
security:
- kind: domain-security
  name: Cosm Domain Security
  slug: cosm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cosm
tags:
- Company
- Immersive Experiences
- Entertainment
- Media
- Sports
- Venues
- Display Technology
- Planetarium
- Content Production
website: https://www.cosm.com/
---
