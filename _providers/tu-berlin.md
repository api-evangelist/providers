---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: true
  source:
  - live probes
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
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.1
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Open Archives Initiative Protocol for Metadata Harvesting (OAI-PMH 2.0) endpoint for DepositOnce, TU Berlin's institutional repository for publications and research data, operated by the University Li
  name: DepositOnce OAI-PMH Interface
  slug: depositonce-oai
- description: DSpace 9.4 REST/HAL API for DepositOnce, exposing communities, collections, items, bitstreams, discovery, versioning, COAR Notify (ldnservices) and usage reports. Anonymous access is genuinely partial
  name: DepositOnce DSpace REST API
  slug: depositonce-rest
- description: 'The institution''s own Shibboleth Identity Provider, operated by the ZECM and registered in the DFN-AAI federation. Its SAML 2.0 metadata is public and machine-readable — 15,920 bytes of XML declaring '
  name: TU Berlin Shibboleth Identity Provider (SAML 2.0 Metadata)
  slug: shibboleth-idp
- description: 'Self-hosted GitLab Enterprise Edition for TU Berlin. Correcting the June 2026 profile, which recorded this API as fully gated: unauthenticated reads of public resources succeed — GET /api/v4/projects '
  name: TU Berlin GitLab API
  slug: gitlab
- description: TU Berlin runs its own Matrix homeserver for institutional messaging, with an Element web client at chat.tu-berlin.de and documentation at docs.chat.tu-berlin.de. The Client-Server API answers unauthe
  name: TU Berlin Matrix Homeserver (Client-Server API)
  slug: matrix
- description: 'ISIS is TU Berlin''s central learning-management system, a Moodle instance on a TU Berlin host. It acts as an LTI 1.3 platform: a public RS256 JWKS is served at /mod/lti/certs.php (200, application/jso'
  name: ISIS (Moodle) LTI 1.3 Platform
  slug: isis-lti
- description: 'tubCloud is TU Berlin''s self-hosted Nextcloud file service, operated by the ZECM on a TU Berlin host. Only the capability probe is public: /status.php returns 200 with Nextcloud 32.0.9 Enterprise. The'
  name: tubCloud (Nextcloud) API
  slug: tubcloud
- description: The University Library's discovery layer runs on Ex Libris Primo at tu-berlin.hosted.exlibrisgroup.com — an institution-specific tenant on a vendor platform, reached from the library pages at www.tu.b
  name: University Library Discovery (Ex Libris Primo)
  slug: library-primo
artifact_total: 15
common:
- group: company
  title: ''
  type: Website
  url: https://www.tu.berlin/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chat.tu-berlin.de/
- group: docs
  title: ''
  type: Documentation
  url: https://depositonce.tu-berlin.de/info/help
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TU-Berlin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tuub
- group: build
  title: ''
  type: SourceCode
  url: https://git.tu-berlin.de/explore/projects
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/tu-berlin/
- group: company
  title: ''
  type: Blog
  url: https://blogs.tu-berlin.de/
- group: operate
  title: ''
  type: Support
  url: https://www.tu.berlin/en/campusmanagement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tu.berlin/en/data-protection
- group: other
  title: ''
  type: IdentityFederation
  url: https://shibboleth.tu-berlin.de/idp/shibboleth
- group: other
  title: ''
  type: IdentityFederation
  url: https://www.tu.berlin/campusmanagement/angebot/shibboleth
- group: other
  title: ''
  type: ResearchRepository
  url: https://depositonce.tu-berlin.de/
- group: build
  title: ''
  type: LibraryCatalog
  url: https://tu-berlin.hosted.exlibrisgroup.com/primo-explore/search?tab=tub_all&vid=TUB
- group: learn
  title: ''
  type: CourseCatalog
  url: https://moseskonto.tu-berlin.de/moses/verzeichnis/index.html
- group: other
  title: ''
  type: ResearchComputing
  url: https://hpc.wiki.tu-berlin.de/
- group: other
  title: ''
  type: AIPolicy
  url: https://digit.zewk.wiki.tu-berlin.de/doku.php?id=ki:richtlinien
- group: build
  title: ''
  type: AITooling
  url: https://www.tu.berlin/en/wm/services/it-services-and-software/pilot-project-chatgpt-edu
- group: auth
  title: ''
  type: Authentication
  url: https://www.tu.berlin/campusmanagement/angebot/shibboleth
- group: auth
  href: https://artifacts.apis.io/tu-berlin/authentication/tu-berlin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tu-berlin-authentication.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tu.berlin/en/campusmanagement/about/legal-provisions
- group: operate
  title: ''
  type: StatusPage
  url: https://www.tu.berlin/campusmanagement/angebot/aktueller-dienste-status
- group: auth
  title: ''
  type: Security
  url: https://www.tu.berlin/en/campusmanagement/it-security
- group: other
  title: ''
  type: ContentSignal
  url: https://www.tu.berlin/robots.txt
- group: auth
  href: https://artifacts.apis.io/tu-berlin/scopes/tu-berlin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tu-berlin-scopes.yml
- group: design
  href: https://artifacts.apis.io/tu-berlin/conformance/tu-berlin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tu-berlin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tu-berlin/well-known/tu-berlin-gitlab-openid-configuration.json
  title: ''
  type: WellKnown
  url: well-known/tu-berlin-gitlab-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/tu-berlin/security/tu-berlin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tu-berlin-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tu-berlin/plans/tu-berlin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tu-berlin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tu-berlin/rate-limits/tu-berlin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tu-berlin-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tu-berlin/finops/tu-berlin-finops.yml
  title: ''
  type: FinOps
  url: finops/tu-berlin-finops.yml
- group: other
  href: https://artifacts.apis.io/tu-berlin/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/tu-berlin/privacy/tu-berlin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tu-berlin-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/tu-berlin/data-license/tu-berlin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tu-berlin-data-license.yml
created: '2026-06-03'
description: 'Technische Universität Berlin (TU Berlin) is a public technical research university in Berlin, Germany, and a member of the Berlin University Alliance and the TU9 alliance of German institutes of technology. It operates no central developer portal, publishes no OpenAPI, AsyncAPI or apis.json of its own, and sells no API product — its programmable footprint is the set of standards-based endpoints its own IT units expose on its own hosts, running third-party software. Confirmed live and unauthenticated: the DepositOnce institutional repository (DSpace 9, OAI-PMH with 15 metadata formats, a REST/HAL API and an OpenSearch description, minting DataCite DOIs under prefix 10.14279); a Shibboleth SAML 2.0 Identity Provider whose federation metadata is public (entityID https://ephraim.tu-berlin.de/shibboleth, DFN-AAI); a self-hosted GitLab whose REST v4 lists 2,851 public projects without credentials and which is its own OAuth2/OIDC provider; a Matrix homeserver (Synapse) with the Client-Server
  API answering openly; and ISIS, the institutional Moodle, acting as an LTI 1.3 platform with a public keyset. Library discovery is an Ex Libris Primo tenant, not TU Berlin engineering. Nothing here is an institution-authored contract, and none is claimed.'
finops:
- has_sources: true
  method: generated
  name: Technical University of Berlin Finops
  primary_unit: ''
  service_category: Education
  slug: tu-berlin-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tu-berlin.png
jsonld:
- class_count: 17
  name: Tu Berlin Context
  property_count: 3
  slug: tu-berlin-context
layout: provider
modified: '2026-08-30'
name: Technical University of Berlin
nav: Providers
network: true
overview: 'Technical University of Berlin is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include University, Higher Education, Education, Technical University, and Germany.


  The Technical University of Berlin catalog on APIs.io includes 1 JSON-LD context.


  Technical University of Berlin''s developer surface includes documentation, engineering blog, support, authentication, and 30 more developer resources.'
plans:
- name: Technical University of Berlin Plans Pricing
  plan_count: 2
  slug: tu-berlin-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Technical University of Berlin Rate Limits
  slug: tu-berlin-rate-limits
scopes:
- name: Technical University of Berlin Scopes
  scope_count: 26
  slug: tu-berlin-scopes
  summary_line: 26 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.89
      facet: regulatory
      mean: 18.4
      score: 44.3
      weight: 0.15
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 16.8
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 32.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 44.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tu-berlin/tu-berlin-2026-06-20T195818.png
security:
- kind: authentication
  name: Technical University of Berlin Authentication
  slug: tu-berlin-authentication
  summary_line: 7 schemes
- kind: domain-security
  name: Technical University of Berlin Domain Security
  slug: tu-berlin-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tu-berlin
tags:
- University
- Higher Education
- Education
- Technical University
- Germany
- Berlin
- Research Data
- Open Access
- Repository
- Library
- Identity Federation
- Course Catalog
- Research Computing
website: https://www.tu.berlin/en
---
