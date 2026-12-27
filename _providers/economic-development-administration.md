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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.eda.gov/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-economic-development-administration
- group: company
  title: ''
  type: Twitter
  url: https://x.com/US_EDA
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCvowkb4AaAVx_oLlash6G9A
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/edagov/
- group: company
  title: ''
  type: Blog
  url: https://www.eda.gov/news
- group: operate
  title: ''
  type: Support
  url: https://www.eda.gov/about/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eda.gov/privacy/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eda.gov/about/operating-policies/disclaimer
- group: auth
  href: https://artifacts.apis.io/economic-development-administration/security/economic-development-administration-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/economic-development-administration-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/economic-development-administration/well-known/economic-development-administration-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/economic-development-administration-well-known.yml
- group: auth
  href: https://artifacts.apis.io/economic-development-administration/authentication/economic-development-administration-authentication.yml
  title: ''
  type: Authentication
  url: authentication/economic-development-administration-authentication.yml
- group: auth
  href: https://artifacts.apis.io/economic-development-administration/scopes/economic-development-administration-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/economic-development-administration-scopes.yml
- group: design
  href: https://artifacts.apis.io/economic-development-administration/conformance/economic-development-administration-conformance.yml
  title: ''
  type: Conformance
  url: conformance/economic-development-administration-conformance.yml
- group: agent
  href: https://artifacts.apis.io/economic-development-administration/llms/economic-development-administration-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/economic-development-administration-llms.txt
- group: commercial
  href: https://artifacts.apis.io/economic-development-administration/plans/economic-development-administration-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/economic-development-administration-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/economic-development-administration/rate-limits/economic-development-administration-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/economic-development-administration-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/economic-development-administration/privacy/economic-development-administration-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/economic-development-administration-privacy-policy.yml
coverage:
  checked: '2026-09-06'
  detail: EDA is a grant-making bureau with no developer program of any kind — its own Drupal sitemap lists 2,805 pages and not one /developers, /api, /docs or /data.json path, its published data are per-state PDFs at /impact/data and XLSX/XLSM files at /performance/tools, and the analytical tools it points at (StatsAmerica, the Regional Innovation Index, U.S. Cluster Mapping) are operated by Indiana University and Harvard Business School rather than by EDA; the only callable host EDA runs is the grantee-only Salesforce portal at sfgrants.eda.gov, whose data endpoints all return 401.
  evidence:
  - status: 403
    url: https://www.eda.gov/sitemap.xml
  - status: 200
    url: http://web.archive.org/web/20260102124750/https://www.eda.gov/sitemap.xml
  - status: 403
    url: https://www.eda.gov/data.json
  - status: 200
    url: https://sfgrants.eda.gov/.well-known/openid-configuration
  - status: 401
    url: https://sfgrants.eda.gov/services/data/v62.0/
  reason: no-developer-program
  state: none
created: '2024-07-11'
description: The U.S. Economic Development Administration (EDA) is an agency in the United States Department of Commerce that provides grants and technical assistance to economically distressed communities in order to generate new employment, help retain existing jobs and stimulate industrial and commercial growth through a variety of investment programs. EDA works with boards and communities across the country on economic development strategies.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/economic-development-administration.png
layout: provider
modified: '2026-09-06'
name: Economic Development Administration
nav: Providers
network: true
overview: 'Economic Development Administration is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Economic Development, Federal Government, Grants, Public Sector, and Regional Development.


  Economic Development Administration''s developer surface includes YouTube channel, engineering blog, support, authentication, and 14 more developer resources.'
plans:
- name: Economic Development Administration Plans Pricing
  plan_count: 0
  slug: economic-development-administration-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: Economic Development Administration Rate Limits
  slug: economic-development-administration-rate-limits
scopes:
- name: Economic Development Administration Scopes
  scope_count: 36
  slug: economic-development-administration-scopes
  summary_line: 36 scopes · authorization_code
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 13.3
      score: 30.2
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.52
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/economic-development-administration/economic-development-administration-2026-06-20T180455.png
security:
- kind: authentication
  name: Economic Development Administration Authentication
  slug: economic-development-administration-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Economic Development Administration Domain Security
  slug: economic-development-administration-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: economic-development-administration
tags:
- Economic Development
- Federal Government
- Grants
- Public Sector
- Regional Development
- Economic Data
website: https://www.eda.gov/
---
