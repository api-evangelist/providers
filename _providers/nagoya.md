---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-20'
api_count: 5
apis:
- description: Institution-operated Shibboleth SAML 2.0 identity provider on the university's own host, published as machine-readable metadata in the GakuNin (学術認証フェデレーション) aggregate. EntityDescriptor ID PI0136JP, e
  name: Nagoya University Shibboleth Identity Provider (GakuNin)
  slug: identity-federation
- description: Open, machine-traversable HTTPS data archive operated by the ERG Science Center at Nagoya University's Institute for Space-Earth Environmental Research (ISEE, formerly STEL). It serves the Arase (ERG)
  name: ERG Science Center data archive (ISEE, Nagoya University)
  slug: ergsc-data-archive
- description: OAI-PMH 2.0 metadata harvesting interface for the NAGOYA Repository, Nagoya University's institutional repository. Verified live 2026-09-01 — verb=Identify returns 200 text/xml with repositoryName "NA
  name: NAGOYA Repository OAI-PMH (NII WEKO3 / JAIRO Cloud tenant)
  slug: repo-oai
- description: Nagoya University is registered in the Research Organization Registry as ROR ID https://ror.org/04chrp450, status active, established 1871, names "Nagoya University" / "名古屋大学" / "Nagoya Daigaku", webs
  name: ROR registration — Nagoya University
  slug: ror-registration
- description: Nagoya University is a participating institution in GakuNin (学術認証フェデレーション), the Japanese national academic access management federation operated by the National Institute of Informatics, and states so
  name: GakuNin academic access management federation membership
  slug: gakunin-federation
artifact_total: 11
common:
- group: company
  title: ''
  type: Website
  url: https://en.nagoya-u.ac.jp/
- group: other
  title: ''
  type: ResearchRepository
  url: https://nagoya.repo.nii.ac.jp/
- group: other
  title: ''
  type: IdentityFederation
  url: https://icts.nagoya-u.ac.jp/ja/services/gakunin/
- group: other
  title: ''
  type: OpenData
  url: https://ergsc.isee.nagoya-u.ac.jp/data/ergsc/
- group: other
  title: ''
  type: ResearchComputing
  url: https://icts.nagoya-u.ac.jp/ja/sc/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.nagoya-u.ac.jp/about-nu/declaration/ai/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://icts.nagoya-u.ac.jp/en/services/
- group: auth
  title: ''
  type: Authentication
  url: https://icts.nagoya-u.ac.jp/en/services/nuid/
- group: operate
  title: ''
  type: Support
  url: https://en.nagoya-u.ac.jp/site/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://en.nagoya-u.ac.jp/site/privacy/
- group: company
  title: ''
  type: Blog
  url: https://en.nagoya-u.ac.jp/research/activities/news/index.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/nagoya-university/
- group: design
  href: https://artifacts.apis.io/nagoya/conformance/nagoya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nagoya-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nagoya/security/nagoya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nagoya-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nagoya/plans/nagoya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nagoya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nagoya/rate-limits/nagoya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nagoya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nagoya/finops/nagoya-finops.yml
  title: ''
  type: FinOps
  url: finops/nagoya-finops.yml
- group: other
  href: https://artifacts.apis.io/nagoya/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/nagoya/json-ld/nagoya-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nagoya-context.jsonld
- group: other
  href: https://artifacts.apis.io/nagoya/privacy/nagoya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nagoya-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/nagoya/ai-preferences/nagoya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nagoya-ai-preferences.yml
created: '2026-06-03'
description: 'Nagoya University (名古屋大学) is a national research university in Nagoya, Aichi, Japan, founded 1871, a member of Japan''s Designated National University group and, since 2020, part of the Tokai National Higher Education and Research System (THERS) alongside Gifu University. It runs no developer portal, publishes no OpenAPI and issues no API keys, and this profile does not pretend otherwise. What it does operate, on its own nagoya-u.ac.jp hosts, are two genuinely institution-run machine surfaces: a Shibboleth SAML 2.0 identity provider (https://shib.nagoya-u.ac.jp/idp/shibboleth) registered in GakuNin, Japan''s academic access management federation, since 2014; and the ERG Science Center at the Institute for Space-Earth Environmental Research, which serves the Arase (ERG) satellite and ground-based observation data archive as an open, machine-traversable HTTPS tree that the pySPEDAS and SPEDAS analysis clients read directly. Its institutional repository, NAGOYA Repository, is
  a TENANT deployment on the National Institute of Informatics'' WEKO3 / JAIRO Cloud platform: the content, the metadata and the library administrators are Nagoya''s, but the OAI-PMH endpoint and its contract are NII''s and are not credited here. The university is registered in ROR (04chrp450) but is a member of neither DataCite nor Crossref — Japanese repositories mint DOIs through JaLC. Student records, course registration, the NU Portal and campus IT all sit behind THERS/GakuNin authentication and are not publicly documented developer APIs. Several relevant surfaces, including the university''s own GakuNin service documentation, exist only in Japanese.'
finops:
- has_sources: true
  method: generated
  name: Nagoya University Finops
  primary_unit: ''
  service_category: Education
  slug: nagoya-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nagoya.png
jsonld:
- class_count: 16
  name: Nagoya Context
  property_count: 6
  slug: nagoya-context
layout: provider
modified: '2026-09-01'
name: Nagoya University
nav: Providers
network: true
overview: 'Nagoya University is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Japan, and Designated National University.


  The Nagoya University catalog on APIs.io includes 1 JSON-LD context.


  Nagoya University''s developer surface includes documentation, authentication, support, engineering blog, and 17 more developer resources.'
plans:
- name: Nagoya University Plans Pricing
  plan_count: 2
  slug: nagoya-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Nagoya University Rate Limits
  slug: nagoya-rate-limits
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 18.4
      score: 22.4
      weight: 0.15
    base: 26.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 16.8
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 26.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.4
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nagoya/nagoya-2026-06-20T185937.png
security:
- kind: authentication
  name: Nagoya University Authentication
  slug: nagoya-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Nagoya University Domain Security
  slug: nagoya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nagoya
tags:
- Education
- Higher Education
- University
- Japan
- Designated National University
- Research
- Research Repository
- Open Access
- OAI-PMH
- Identity Federation
- Shibboleth
- Research Data
- Research Computing
website: https://en.nagoya-u.ac.jp/
---
