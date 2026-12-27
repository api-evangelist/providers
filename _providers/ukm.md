---
access_model:
  confidence: high
  label: Free · No signup, no developer portal
  onboarding: unknown
  pricing: free
  public: true
  source:
  - probed
  - authentication
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 23.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: EPrints repository of journal articles published by UKM faculties, institutes and UKM Press, registered in OpenDOAR (record 2122) and ROAR as supporting OAI-PMH 2.0 via its EPrints oai2 interface. The
  name: UKM Journal Article Repository (OAI-PMH) — unreachable
  slug: journal-article-repository-oai
- description: 'Three Crossref memberships are held by units of Universiti Kebangsaan Malaysia, together accounting for 16,447 registered DOIs: member 7332, Penerbit Universiti Kebangsaan Malaysia (UKM Press), prefix'
  name: Crossref DOI Registration (UKM Press and UKM faculties)
  slug: crossref-membership
- description: Universiti Kebangsaan Malaysia is registered in the Research Organization Registry as https://ror.org/00bw8d226, created 2018-11-14 and last modified 2026-07-20. The record declares both of the instit
  name: ROR Organization Registration
  slug: ror-registration
- description: Perpustakaan Tun Seri Lanang runs its research and subject guides on a Springshare LibGuides tenant at ukm.libguides.com — an institution-specific subdomain on a vendor platform. The guides, the conte
  name: Springshare LibGuides (tenant deployment)
  slug: libguides-tenant
- description: UKM Library's off-campus access to licensed e-resources runs on a RemoteXs tenant at eresourcesptsl.ukm.remotexs.co — a vendor host carrying a UKM-specific account. The entitlement and the user popula
  name: RemoteXs E-Resources Proxy (tenant deployment)
  slug: remotexs-tenant
- baseURL: https://sso.ukm.my/saml2/idp
  baseurl_source: declared
  description: SAML 2.0 metadata publication.
  name: Universiti Kebangsaan Malaysia Metadata API
  slug: ukm-metadata-api
- baseURL: https://ejournal.ukm.my/index.php/index
  baseurl_source: contract
  description: Open Archives Initiative Protocol for Metadata Harvesting, version 2.0.
  name: Universiti Kebangsaan Malaysia OAI PMH API
  slug: ukm-oai-pmh-api
- baseURL: https://sso.ukm.my/saml2/idp
  baseurl_source: declared
  description: SAML 2.0 browser SSO and single logout profiles.
  name: Universiti Kebangsaan Malaysia Single Sign-On API
  slug: ukm-single-sign-on-api
- description: 'The public WordPress REST API (wp-json) of the Universiti Kebangsaan Malaysia website at www.ukm.my/portal: the route index of the site''s content management system, catalogued as one site surface rath'
  name: Universiti Kebangsaan Malaysia Website (WordPress REST)
  slug: ukm-my-portal-website-wordpress-rest
artifact_total: 18
common:
- group: company
  title: ''
  type: Website
  url: https://www.ukm.my/portal/
- group: company
  title: Berita UKM — the university news site, a second self-hosted WordPress installation
  type: Blog
  url: https://www.ukm.my/beritaukm/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ukm.my/beritaukm/feed/
- group: docs
  title: WordPress wp/v2 route index — the only self-describing document UKM serves. It is not documentation the university wrote.
  type: APIReference
  url: https://www.ukm.my/portal/wp-json/
- group: other
  title: SSO@UKM SAML 2.0 identity provider metadata (self-published; not in eduGAIN)
  type: IdentityFederation
  url: https://sso.ukm.my/saml2/idp/metadata.php
- group: other
  title: UKM Learning and Research Repository — self-hosted DSpace 6.3
  type: ResearchRepository
  url: https://ptsldigital.ukm.my/
- group: other
  title: UKM e-Journal System — self-hosted Open Journal Systems 2.4.8.1
  type: ResearchRepository
  url: https://ejournal.ukm.my/
- group: build
  title: Perpustakaan Tun Seri Lanang — the library's web presence. No catalog or discovery API was found. The GEMILANG discovery service at gemilang.ukm.my did not answer on 2026-09-01.
  type: LibraryCatalog
  url: https://www.ukm.my/ptsl/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/universitikebangsaanmalaysia/
- group: auth
  href: https://artifacts.apis.io/ukm/authentication/ukm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ukm-authentication.yml
- group: design
  href: https://artifacts.apis.io/ukm/conformance/ukm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ukm-conformance.yml
- group: design
  href: https://artifacts.apis.io/ukm/errors/ukm-errors.yml
  title: ''
  type: Errors
  url: errors/ukm-errors.yml
- group: design
  href: https://artifacts.apis.io/ukm/lifecycle/ukm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ukm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ukm/vocabulary/ukm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ukm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ukm/json-ld/ukm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ukm-context.jsonld
- group: auth
  href: https://artifacts.apis.io/ukm/security/ukm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ukm-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ukm/plans/ukm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ukm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ukm/rate-limits/ukm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ukm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ukm/finops/ukm-finops.yml
  title: ''
  type: FinOps
  url: finops/ukm-finops.yml
- group: other
  href: https://artifacts.apis.io/ukm/review.yml
  title: ''
  type: Review
  url: review.yml
created: '2026-06-03'
description: 'Universiti Kebangsaan Malaysia (UKM), The National University of Malaysia, is a public research university in Bangi, Selangor, established 1970, ROR https://ror.org/00bw8d226. It publishes no developer portal, no API documentation, no OpenAPI, no changelog, no status page, no robots.txt, no sitemap.xml and no llms.txt — every one of those returns 404 on www.ukm.my. What it does operate, on its own domain and its own infrastructure, is four unauthenticated machine-readable surfaces that it has never described anywhere. The largest is its own identity provider: SSO@UKM at sso.ukm.my is a SimpleSAMLphp SAML 2.0 IdP publishing unauthenticated metadata with signing and encryption keys, SSO and SLO bindings and a technical contact, and it is demonstrably in production — the library''s LibQuest service hands an unauthenticated visitor straight to it as SAML SP smuSSO-sp. UKM is nevertheless absent from eduGAIN; a scan of all 10,615 eduGAIN entities on 2026-09-01 found no ukm.my entity
  while sixteen other Malaysian institutions are registered through SIFULAN. The scholarly surfaces are two live OAI-PMH 2.0 endpoints run by Perpustakaan Tun Seri Lanang (the UKM Library): the DSpace 6.3 UKM Learning and Research Repository at ptsldigital.ukm.my with twelve metadata formats, and the OJS 2.4.8.1 UKM e-Journal System at ejournal.ukm.my with five formats and 100 sets — the latter never previously catalogued here. Both platforms are years past end of support. Behind them sits a real identifier footprint: three Crossref memberships owned by UKM units, led by UKM Press with prefix 10.17576 and 16,243 DOIs. A third repository, journalarticle.ukm.my, is registered in OpenDOAR and ROAR but has not answered on port 80 or 443 across probes in June and September 2026. The fourth surface is incidental rather than intentional: UKM runs its web estate on self-hosted WordPress and leaves the wp/v2 REST API open for unauthenticated reads — 314 routes on the main portal, a second installation
  on the Berita UKM news site. It is the closest thing the university has to a public read API for its own content, and nothing about it is documented or governed. Nothing in this profile is a vendor contract attributed to UKM. Two vendor tenancies are recorded as relationships only — Springshare LibGuides and a RemoteXs e-resources proxy. No course catalog, open data portal, research computing or library discovery API was found; the GEMILANG discovery service did not answer.'
examples:
- key_count: 11
  name: Universiti Kebangsaan Malaysia Portal Wp Json Root
  slug: ukm-portal-wp-json-root
finops:
- has_sources: true
  method: generated
  name: Universiti Kebangsaan Malaysia Finops
  primary_unit: ''
  service_category: Education
  slug: ukm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ukm.png
json_schemas:
- name: UKM Web Content — WordPress page record
  property_count: 23
  slug: ukm-wordpress-page
jsonld:
- class_count: 20
  name: Ukm Context
  property_count: 0
  slug: ukm-context
layout: provider
modified: '2026-09-01'
name: Universiti Kebangsaan Malaysia
nav: Providers
network: true
overview: 'Universiti Kebangsaan Malaysia publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Metadata API, OAI PMH API, Single Sign-On API, and 6 more. Tagged areas include University, Higher Education, Education, Research, and Malaysia.


  The Universiti Kebangsaan Malaysia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Universiti Kebangsaan Malaysia''s developer surface includes engineering blog, API reference, authentication, and 17 more developer resources.'
plans:
- name: Universiti Kebangsaan Malaysia Plans Pricing
  plan_count: 2
  slug: ukm-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Universiti Kebangsaan Malaysia Rate Limits
  slug: ukm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Universiti Kebangsaan Malaysia API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 7
    warn: 3
  slug: ukm-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 18.4
      score: 13.5
      weight: 0.15
    base: 30.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.24
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.5
    catalog_earned_first_party: 11.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 28.8
    contract_quality: 55.0
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ukm/ukm-2026-06-20T200011.png
security:
- kind: authentication
  name: Universiti Kebangsaan Malaysia Authentication
  slug: ukm-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Universiti Kebangsaan Malaysia Domain Security
  slug: ukm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ukm
tags:
- University
- Higher Education
- Education
- Research
- Malaysia
- Southeast Asia
- Identity Federation
- SAML
- Research Repository
- Institutional Repository
- OAI-PMH
- Open Access
- Scholarly Publishing
- Library
- Theses
website: https://www.ukm.my/portal/
---
