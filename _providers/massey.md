---
access_model:
  confidence: medium
  label: Free · open harvesting endpoints, key-gated general API
  onboarding: unknown
  pricing: free
  public: true
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Massey University's own SAML 2.0 / Shibboleth Identity Provider. The metadata document is public, machine-readable and continuously published to federation partners. It advertises SAML 2.0, SAML 1.1 a
  name: Massey University Shibboleth Identity Provider
  slug: idp-shibboleth
- description: Massey University's Microsoft Entra ID tenant, discoverable by domain. The OpenID Connect discovery document is public and machine-readable and gives the issuer, authorization, token and JWKS endpoint
  name: Massey University Microsoft Entra ID Tenant
  slug: entra-id
- description: 'Massey University is a DataCite member organization within the DataCite New Zealand consortium and mints DOIs through two active repositories - massey.eqpliw, "Pātaka Rangahau Massey Research Online" '
  name: DataCite Membership — Massey University
  slug: datacite
- description: Massey University registers DOIs with Crossref under member id 12895, prefixes 10.33217 and 10.54322, 314 DOIs recorded (22 current, 292 backfile). A second Massey member, 22782, covers the Centre for
  name: Crossref Membership — Massey University
  slug: crossref
- description: Massey University's entry in the Research Organization Registry. This is the canonical machine-readable identifier for the institution and the anchor every other registry record in this profile points
  name: ROR Registration — Massey University
  slug: ror
- description: '"Discover" is Massey University Library''s discovery layer, an EBSCO Discovery Service tenancy under customer scope 4egzpd, selected by the library in 2012. It searches the library catalogue and subscr'
  name: Discover — EBSCO Discovery Service (Massey tenancy)
  slug: ebsco-discover
- description: Massey University Library's opening hours, room bookings and events run on a Springshare LibCal tenancy. LibCal exposes a REST API at /api/1.1/ which returned HTTP 403 without credentials on 2026-09-0
  name: Massey Library Hours & Bookings — Springshare LibCal (Massey tenancy)
  slug: libcal
- description: Massey University Library's public enquiry and FAQ service, running on a Springshare LibAnswers tenancy. Verified live 2026-09-01. Springshare's contract, Massey's tenancy and Massey's content.
  name: Massey Library Enquiries — Springshare LibAnswers (Massey tenancy)
  slug: libanswers
- baseURL: https://mro.massey.ac.nz/server/oai/request
  baseurl_source: declared
  conformant_ops: 2
  description: Communities, collections, items and bitstreams.
  name: Massey University Core API
  slug: massey-core-api
- baseURL: https://mro.massey.ac.nz/server/oai/request
  baseurl_source: declared
  conformant_ops: 1
  description: Search and browse indexes.
  name: Massey University Discovery API
  slug: massey-discovery-api
- baseURL: https://mro.massey.ac.nz/server/oai/request
  baseurl_source: declared
  description: Massey news system data.
  name: Massey University News API
  slug: massey-news-api
- baseURL: https://mro.massey.ac.nz/server/oai/request
  baseurl_source: declared
  conformant_ops: 1
  description: The Root API from Massey University — 1 operation(s) for root.
  name: Massey University Root API
  slug: massey-root-api
artifact_total: 26
common:
- group: company
  title: ''
  type: Website
  url: https://www.massey.ac.nz/
- group: docs
  title: ''
  type: Documentation
  url: https://www.massey.ac.nz/api/v1/
- group: docs
  title: ''
  type: APIReference
  url: https://www.massey.ac.nz/api/v1/
- group: other
  title: ''
  type: ResearchRepository
  url: https://mro.massey.ac.nz/
- group: other
  title: ''
  type: IdentityFederation
  url: https://idp.massey.ac.nz/idp/shibboleth
- group: build
  title: ''
  type: LibraryCatalog
  url: https://www.massey.ac.nz/study/library/how-to-find-information-and-resources/using-discover-to-get-started/
- group: other
  title: ''
  type: AIPolicy
  url: https://www.massey.ac.nz/study/study-and-assignment-support-and-guides/academic-integrity-student-guide/artificial-intelligence-ai-usage-and-detection/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Massey-Uni
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.massey.ac.nz/about/policies-procedures-and-guidelines/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.massey.ac.nz/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.massey.ac.nz/about/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://sites.massey.ac.nz/library/
- group: company
  title: ''
  type: BlogRSS
  url: https://sites.massey.ac.nz/library/feed/
- group: company
  title: ''
  type: News
  url: https://www.massey.ac.nz/about/news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/massey-university/
- group: docs
  href: https://artifacts.apis.io/massey/openapi/_original/massey-mapi-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/massey-mapi-openapi.yml
- group: docs
  href: https://artifacts.apis.io/massey/openapi/_original/massey-mro-dspace-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/massey-mro-dspace-openapi.yml
- group: docs
  href: https://artifacts.apis.io/massey/json-schema/massey-mapi-envelope.json
  title: ''
  type: JSONSchema
  url: json-schema/massey-mapi-envelope.json
- group: docs
  href: https://artifacts.apis.io/massey/json-schema/massey-mro-dspace-root.json
  title: ''
  type: JSONSchema
  url: json-schema/massey-mro-dspace-root.json
- group: auth
  href: https://artifacts.apis.io/massey/authentication/massey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/massey-authentication.yml
- group: design
  href: https://artifacts.apis.io/massey/errors/massey-errors.yml
  title: ''
  type: Errors
  url: errors/massey-errors.yml
- group: design
  href: https://artifacts.apis.io/massey/conformance/massey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/massey-conformance.yml
- group: design
  href: https://artifacts.apis.io/massey/vocabulary/massey-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/massey-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/massey/lifecycle/massey-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/massey-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/massey/rules/massey-openapi-rules.yml
  title: ''
  type: Rules
  url: rules/massey-openapi-rules.yml
- group: design
  href: https://artifacts.apis.io/massey/json-ld/massey-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/massey-context.jsonld
- group: auth
  href: https://artifacts.apis.io/massey/security/massey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/massey-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/massey/plans/massey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/massey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/massey/rate-limits/massey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/massey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/massey/finops/massey-finops.yml
  title: ''
  type: FinOps
  url: finops/massey-finops.yml
- group: other
  href: https://artifacts.apis.io/massey/review.yml
  title: ''
  type: Review
  url: review.yml
- group: other
  href: https://artifacts.apis.io/massey/privacy/massey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/massey-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/massey/ai-preferences/massey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/massey-ai-preferences.yml
created: '2026-06-03'
description: 'Massey University (Te Kunenga ki Pūrehuroa) is a public research university in New Zealand with campuses in Palmerston North (Manawatū), Wellington and Albany (Auckland). Its machine-readable footprint is real but small, and it is three different things at once. The university itself operates three callable surfaces: an OAI-PMH 2.0 endpoint and a DSpace 8.3 HAL/JSON REST API on its own host for Massey Research Online / Pātaka Rangahau, and the M-API, a news, events and staff-directory web service documented at www.massey.ac.nz/api/v1/ which is live and answering but API-key gated, self-described as unsupported, and closed to new key applications; the later M-API v1_2 host, api.massey.ac.nz, now states the service is no longer available. It operates two identity surfaces that are stronger than any of its APIs: a Shibboleth SAML 2.0 Identity Provider at idp.massey.ac.nz published through the Tuakiri Federation and eduGAIN, and a Microsoft Entra ID tenant discoverable by domain.
  And it is registered in three identifier registries - DataCite (as a DataCite New Zealand consortium organization with two repositories), Crossref (two members, three prefixes) and ROR. Everything else that looks like a Massey API is a vendor''s: library discovery is EBSCO Discovery Service, opening hours and enquiries run on Springshare LibCal and LibAnswers. There is no central developer portal, no published API catalog, no llms.txt and no .well-known/apis.json.'
examples:
- key_count: 10
  name: Massey University Idp Metadata Summary
  slug: massey-idp-metadata-summary
- key_count: 2
  name: Massey University Mro Communities
  slug: massey-mro-communities
- key_count: 2
  name: Massey University Mro Root
  slug: massey-mro-root
finops:
- has_sources: true
  method: generated
  name: Massey University Finops
  primary_unit: ''
  service_category: Education
  slug: massey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/massey.png
json_schemas:
- name: Massey M-API Response Envelope
  property_count: 4
  slug: massey-mapi-envelope
- name: Massey M-API News Article
  property_count: 12
  slug: massey-mapi-news-article
- name: Massey Research Online Repository Root
  property_count: 6
  slug: massey-mro-dspace-root
- name: Massey Research Online Paged HAL Collection
  property_count: 3
  slug: massey-mro-paged-hal
jsonld:
- class_count: 14
  name: Massey Context
  property_count: 2
  slug: massey-context
layout: provider
modified: '2026-09-16'
name: Massey University
nav: Providers
network: true
overview: 'Massey University publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Core API, Discovery API, News API, and 9 more. Tagged areas include Education, Higher Education, University, New Zealand, and Research.


  The Massey University catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Massey University''s developer surface includes documentation, API reference, support, engineering blog, product news, authentication, and 27 more developer resources.'
plans:
- name: Massey University Plans Pricing
  plan_count: 2
  slug: massey-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Massey University Rate Limits
  slug: massey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 7
  extends: []
  name: Massey University — openapi rules
  rule_count: 7
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 3
  slug: massey-openapi-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 18.4
      score: 20.9
      weight: 0.15
    base: 27.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.06
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 10.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 11.4
    contract_quality: 32.3
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 28.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/massey/massey-2026-06-20T185021.png
security:
- kind: authentication
  name: Massey University Authentication
  slug: massey-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Massey University Domain Security
  slug: massey-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: massey
tags:
- Education
- Higher Education
- University
- New Zealand
- Research
- Research Data
- Open Access
- Institutional Repository
- OAI-PMH
- DSpace
- Identity Federation
- Shibboleth
- SAML
- DataCite
- Crossref
- Library
website: https://www.massey.ac.nz/
---
