---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 96
  human_in_the_loop: 4
  name: Utrecht University Agentic Access
  operation_count: 121
  slug: utrecht-agentic-access
  summary_line: 121 operations · 96 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: 'OAI-PMH 2.0 metadata harvesting interface for the Utrecht University Library institutional repository. Verified live 2026-08-30 on DSpace 9.0: Identify, ListMetadataFormats and ListRecords all answer,'
  name: Utrecht University Repository OAI-PMH
  slug: repository-oai
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The admin API from Utrecht University — 1 operation(s) for admin.
  name: Utrecht University Admin API
  slug: utrecht-admin-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The browse API from Utrecht University — 4 operation(s) for browse.
  name: Utrecht University Browse API
  slug: utrecht-browse-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The data_access_token API from Utrecht University — 4 operation(s) for data_access_token.
  name: Utrecht University Data Access Token API
  slug: utrecht-data-access-token-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The datarequest API from Utrecht University — 34 operation(s) for datarequest.
  name: Utrecht University Datarequest API
  slug: utrecht-datarequest-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The folder API from Utrecht University — 7 operation(s) for folder.
  name: Utrecht University Folder API
  slug: utrecht-folder-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The groups API from Utrecht University — 15 operation(s) for groups.
  name: Utrecht University Groups API
  slug: utrecht-groups-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The meta API from Utrecht University — 2 operation(s) for meta.
  name: Utrecht University Meta API
  slug: utrecht-meta-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The meta_form API from Utrecht University — 2 operation(s) for meta_form.
  name: Utrecht University Meta Form API
  slug: utrecht-meta-form-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The notifications API from Utrecht University — 3 operation(s) for notifications.
  name: Utrecht University Notifications API
  slug: utrecht-notifications-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The provenance API from Utrecht University — 1 operation(s) for provenance.
  name: Utrecht University Provenance API
  slug: utrecht-provenance-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The publication_troubleshoot API from Utrecht University — 1 operation(s) for publication_troubleshoot.
  name: Utrecht University Publication Troubleshoot API
  slug: utrecht-publication-troubleshoot-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The research API from Utrecht University — 13 operation(s) for research.
  name: Utrecht University Research API
  slug: utrecht-research-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The revisions API from Utrecht University — 3 operation(s) for revisions.
  name: Utrecht University Revisions API
  slug: utrecht-revisions-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The schema API from Utrecht University — 1 operation(s) for schema.
  name: Utrecht University Schema API
  slug: utrecht-schema-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The schema_transformation API from Utrecht University — 1 operation(s) for schema_transformation.
  name: Utrecht University Schema Transformation API
  slug: utrecht-schema-transformation-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The settings API from Utrecht University — 2 operation(s) for settings.
  name: Utrecht University Settings API
  slug: utrecht-settings-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The stats API from Utrecht University — 4 operation(s) for stats.
  name: Utrecht University Stats API
  slug: utrecht-stats-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The vault API from Utrecht University — 16 operation(s) for vault.
  name: Utrecht University Vault API
  slug: utrecht-vault-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The vault_archive API from Utrecht University — 3 operation(s) for vault_archive.
  name: Utrecht University Vault Archive API
  slug: utrecht-vault-archive-api
- baseURL: https://portal.yoda.uu.nl/api
  baseurl_source: declared
  description: The vault_deaccession API from Utrecht University — 4 operation(s) for vault_deaccession.
  name: Utrecht University Vault Deaccession API
  slug: utrecht-vault-deaccession-api
- description: 'The DSpace 9.0 HAL/JSON REST API behind the Utrecht University Repository. Openly readable without a key: the root at /server/api enumerates ~60 link relations, and /server/api/discover/search/objects'
  name: Utrecht University Repository REST API
  slug: repository-rest
- description: Signed SAML 2.0 EntityDescriptor for Utrecht University's identity provider, served as XML at a stable URL and carried in SURFconext's national federation metadata. Machine-readable, institution-opera
  name: Utrecht University SAML 2.0 Identity Provider Metadata
  slug: identity-federation
- description: 'Utrecht University''s current research information system and public research portal, running on Elsevier Pure. Two machine doors were probed on 2026-08-30: the Pure Web Service REST API at /ws/api, wh'
  name: Utrecht University Research Portal (Elsevier Pure tenancy)
  slug: pure-research-portal
artifact_total: 60
collections:
- collection_type: open
  name: Yoda core admin API
  slug: open-utrecht-admin-api
- collection_type: open
  name: Yoda core admin browse API
  slug: open-utrecht-browse-api
- collection_type: open
  name: Yoda core admin data_access_token API
  slug: open-utrecht-data-access-token-api
- collection_type: open
  name: Yoda core admin datarequest API
  slug: open-utrecht-datarequest-api
- collection_type: open
  name: Yoda core admin folder API
  slug: open-utrecht-folder-api
- collection_type: open
  name: Yoda core admin groups API
  slug: open-utrecht-groups-api
- collection_type: open
  name: Yoda core admin meta API
  slug: open-utrecht-meta-api
- collection_type: open
  name: Yoda core admin meta_form API
  slug: open-utrecht-meta-form-api
- collection_type: open
  name: Yoda core admin notifications API
  slug: open-utrecht-notifications-api
- collection_type: open
  name: Yoda core admin provenance API
  slug: open-utrecht-provenance-api
- collection_type: open
  name: Yoda core admin publication_troubleshoot API
  slug: open-utrecht-publication-troubleshoot-api
- collection_type: open
  name: Yoda core admin research API
  slug: open-utrecht-research-api
- collection_type: open
  name: Yoda core admin revisions API
  slug: open-utrecht-revisions-api
- collection_type: open
  name: Yoda core admin schema API
  slug: open-utrecht-schema-api
- collection_type: open
  name: Yoda core admin schema_transformation API
  slug: open-utrecht-schema-transformation-api
- collection_type: open
  name: Yoda core admin settings API
  slug: open-utrecht-settings-api
- collection_type: open
  name: Yoda core admin stats API
  slug: open-utrecht-stats-api
- collection_type: open
  name: Yoda core admin vault API
  slug: open-utrecht-vault-api
- collection_type: open
  name: Yoda core admin vault_archive API
  slug: open-utrecht-vault-archive-api
- collection_type: open
  name: Yoda core admin vault_deaccession API
  slug: open-utrecht-vault-deaccession-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.uu.nl/en/organisation/news
- group: other
  href: https://artifacts.apis.io/utrecht/capabilities/utrecht-capability-edges.yml
  title: Utrecht University Business Capability Map
  type: CapabilityMap
  url: capabilities/utrecht-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/UtrechtUniversity/yoda-ruleset/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/UtrechtUniversity/yoda-ruleset/blob/development/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/UtrechtUniversity/.github/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/UtrechtUniversity/yoda-ruleset/blob/development/LICENSE
- group: agent
  href: https://artifacts.apis.io/utrecht/agentic-access/utrecht-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/utrecht-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/utrecht/security/utrecht-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/utrecht-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/utrecht/security/utrecht-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utrecht-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/utrecht/authentication/utrecht-authentication.yml
  title: ''
  type: Authentication
  url: authentication/utrecht-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.uu.nl/en
- group: build
  title: ''
  type: GitHub
  url: https://github.com/UtrechtUniversity
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/utrecht-university/
- group: other
  title: ''
  type: Repository
  url: https://dspace.library.uu.nl/
- group: commercial
  href: https://artifacts.apis.io/utrecht/plans/utrecht-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/utrecht-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/utrecht/rate-limits/utrecht-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/utrecht-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/utrecht/finops/utrecht-finops.yml
  title: ''
  type: FinOps
  url: finops/utrecht-finops.yml
- group: other
  href: https://artifacts.apis.io/utrecht/review.yml
  title: ''
  type: Review
  url: review.yml
- group: docs
  title: Yoda platform documentation
  type: Documentation
  url: https://utrechtuniversity.github.io/yoda/
- group: docs
  title: Utrecht University Repository REST API root
  type: APIReference
  url: https://dspace.library.uu.nl/server/api
- group: other
  title: Utrecht University Repository (DSpace 9.0)
  type: ResearchRepository
  url: https://dspace.library.uu.nl/
- group: other
  title: Utrecht University Research Portal (Elsevier Pure tenancy)
  type: ResearchRepository
  url: https://research-portal.uu.nl/
- group: other
  title: SAML 2.0 IdP metadata, registered in SURFconext
  type: IdentityFederation
  url: https://login.uu.nl/nidp/saml2/metadata
- group: other
  title: Yoda research data management portal
  type: ResearchComputing
  url: https://portal.yoda.uu.nl/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.uu.nl/en/disclaimer
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.uu.nl/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.uu.nl/en/contact
- group: design
  href: https://artifacts.apis.io/utrecht/conformance/utrecht-domain-standards.yml
  title: ''
  type: Conformance
  url: conformance/utrecht-domain-standards.yml
- group: auth
  title: security.txt (301 from /.well-known/security.txt)
  type: VulnerabilityDisclosure
  url: https://www.uu.nl/sites/default/files/security.txt
- group: commercial
  href: https://artifacts.apis.io/utrecht/terms/utrecht-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/utrecht-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/utrecht/data-license/utrecht-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/utrecht-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/utrechtuniversity/claude-code-template
created: '2026-06-03'
description: 'Utrecht University (Universiteit Utrecht) is a public research university in Utrecht, Netherlands, founded in 1636 and a member of the League of European Research Universities. It is one of the few universities in this catalog whose largest machine-readable surface is its OWN engineering rather than a vendor''s: Utrecht authors and operates Yoda, a GPL-3.0 iRODS-based research data management platform (github.com/UtrechtUniversity/yoda-ruleset), and runs it in production at portal.yoda.uu.nl. The Yoda HTTP API is real but not open — every call redirects to SolisID login unless it carries a session cookie or a Yoda data access token — so the OpenAPIs in this repo describe a live institution-operated API that no anonymous client can call. Alongside it the University Library runs a DSpace 9.0 institutional repository whose REST API and OAI-PMH interface are both openly readable at dspace.library.uu.nl, and IT Services operates a SAML 2.0 identity provider registered in the SURFconext
  federation. The research information system is NOT Utrecht''s: research-portal.uu.nl is an Elsevier Pure tenancy (uu.elsevierpure.com), recorded here as a tenant relationship and not as Utrecht''s contract. There is no central developer portal, no api.uu.nl, no public course-catalog or campus API, and no published API terms or rate limits; OSIRIS, the student administration system, returns 403 to unauthenticated clients.'
examples:
- key_count: 9
  name: Utrecht University Yoda Datarequest Submit Example
  slug: utrecht-yoda-datarequest-submit-example
- key_count: 10
  name: Utrecht University Yoda Folder Submit Example
  slug: utrecht-yoda-folder-submit-example
finops:
- has_sources: true
  method: generated
  name: Utrecht University Finops
  primary_unit: ''
  service_category: Education
  slug: utrecht-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/utrecht.png
json_schemas:
- name: Yoda API Error Result
  property_count: 3
  slug: utrecht-yoda-error
- name: Yoda API Result
  property_count: 3
  slug: utrecht-yoda-result
json_structures:
- name: Utrecht University Yoda Error Structure
  property_count: 3
  slug: utrecht-yoda-error-structure
- name: Utrecht University Yoda Result Structure
  property_count: 3
  slug: utrecht-yoda-result-structure
jsonld:
- class_count: 19
  name: Utrecht Context
  property_count: 3
  slug: utrecht-context
layout: provider
modified: '2026-10-06'
name: Utrecht University
nav: Providers
network: true
overview: 'Utrecht University publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Admin API, Browse API, Data Access Token API, and 21 more. Tagged areas include Education, Higher Education, University, Netherlands, and Europe.


  The Utrecht University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Utrecht University''s developer surface includes engineering blog, authentication, GitHub presence, documentation, API reference, support, and 26 more developer resources.'
plans:
- name: Utrecht University Plans Pricing
  plan_count: 2
  slug: utrecht-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Utrecht University Rate Limits
  slug: utrecht-rate-limits
rules:
- authorship: generated
  effective_rule_count: 4
  extends: []
  name: Utrecht University — jsonschema rules
  rule_count: 4
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 3
  slug: utrecht-jsonschema-spectral-rules
- authorship: derived
  effective_rule_count: 8
  extends: []
  name: Utrecht University API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: utrecht-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.39
      facet: regulatory
      mean: 18.4
      score: 34.3
      weight: 0.15
    - against: base
      contribution: 1.16
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 38.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.34
  coverage:
    artifact_dirs: 26
    catalog_earned: 57.7
    catalog_earned_first_party: 0.0
    catalog_gap: 57.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 9.8
    contract_quality: 57.4
    developer_ergonomics: 41.2
    discoverability: 66.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  open_source:
    applies: true
    score: 50.0
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 20
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/utrecht/utrecht-2026-06-20T200730.png
security:
- kind: authentication
  name: Utrecht University Authentication
  slug: utrecht-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Utrecht University Domain Security
  slug: utrecht-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Utrecht University Vulnerability Disclosure
  slug: utrecht-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: utrecht
tags:
- Education
- Higher Education
- University
- Netherlands
- Europe
- Research Data
- Research Data Management
- Institutional Repository
- Identity Federation
- OAI-PMH
- Open Access
- Open Science
- Library
- Open Source
website: https://www.uu.nl/en
---
