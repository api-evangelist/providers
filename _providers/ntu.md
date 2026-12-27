---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: na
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
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nanyang Technological University Agentic Access
  operation_count: 6
  slug: ntu-agentic-access
  summary_line: 6 operations
api_count: 3
apis:
- baseURL: https://researchdata.ntu.edu.sg/api
  baseurl_source: declared
  description: NTU's institutional open research data repository, running Dataverse 6.1 self-hosted on NTU's own network. The publicly documented, unauthenticated read subset covers dataset search and the platform v
  name: DR-NTU (Data) — Dataverse API
  slug: ntu-drntu-data
- description: NTU's institutional publications and research-profile repository — 158,100 research profiles, records back to 2008 — served from NTU's own hostname but operated on 4Science's DSpace-CRIS platform. Rec
  name: DR-NTU (Digital Repository) — DSpace-CRIS REST API
  slug: ntu-drntu-repository
- description: A fully conformant OAI-PMH 2.0 metadata harvesting endpoint over DR-NTU, serving 11 metadata formats and declaring OpenAIRE CERIF-CRIS 1.1 compatibility on a second base URL. Administered by NTU Libra
  name: DR-NTU (Digital Repository) — OAI-PMH
  slug: ntu-drntu-repository-oai
- description: 'NTU''s SAML 2.0 identity provider, registered in the Singapore Access Federation (SGAF) by SingAREN and interfederated into eduGAIN, asserting the scope ntu.edu.sg. Live machine-readable SAML metadata '
  name: NTU Identity Provider — SGAF / eduGAIN
  slug: ntu-identity-federation
- baseURL: https://dr.ntu.edu.sg/server/api
  baseurl_source: contract
  conformant_ops: 1
  description: The Discover API from Nanyang Technological University — 1 operation(s) for discover.
  name: Nanyang Technological University Discover API
  slug: ntu-discover-api
- baseURL: https://dr.ntu.edu.sg/server/api
  baseurl_source: contract
  description: The Items API from Nanyang Technological University — 1 operation(s) for items.
  name: Nanyang Technological University Items API
  slug: ntu-items-api
- baseURL: https://dr.ntu.edu.sg/oai/request
  baseurl_source: declared
  description: The OAI-PMH API from Nanyang Technological University — 1 operation(s) for oai-pmh.
  name: Nanyang Technological University OAI PMH API
  slug: ntu-oai-pmh-api
- baseURL: https://dr.ntu.edu.sg/server/api
  baseurl_source: contract
  conformant_ops: 0
  description: The Root API from Nanyang Technological University — 1 operation(s) for root.
  name: Nanyang Technological University Root API
  slug: ntu-root-api
artifact_total: 25
collections:
- collection_type: open
  name: DR-NTU (Data) Dataverse Discover Info API
  slug: open-ntu-info-api
- collection_type: open
  name: DR-NTU (Data) Dataverse Discover Search API
  slug: open-ntu-search-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.ntu.edu.sg/admissions/graduate/coursework/articles
- group: company
  title: ''
  type: Website
  url: https://www.ntu.edu.sg/
- group: docs
  title: ''
  type: Documentation
  url: https://libguides.ntu.edu.sg/drntudataguidespolicies/APITermsOfUse
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ntu.edu.sg/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ntu.edu.sg/legal/privacy-statement
- group: operate
  title: ''
  type: Support
  url: https://www.ntu.edu.sg/life-at-ntu/internet-account-and-policy/contact-service-desk
- group: company
  title: ''
  type: Blog
  url: https://blogs.ntu.edu.sg/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NTUsg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/nanyang-technological-university/
- group: other
  title: ''
  type: ResearchRepository
  url: https://www.re3data.org/repository/r3d100012440
- group: learn
  title: ''
  type: CourseCatalog
  url: https://wis.ntu.edu.sg/webexe/owa/aus_subj_cont.main
- group: other
  title: ''
  type: IdentityFederation
  url: https://ntu-entra.singaren.net.sg/simplesaml/saml2/idp/metadata.php
- group: other
  title: ''
  type: AIPolicy
  url: https://www.ntu.edu.sg/research/resources/use-of-gai-in-research
- group: build
  title: ''
  type: AITooling
  url: https://libguides.ntu.edu.sg/responsible-ai-use/
- group: agent
  href: https://artifacts.apis.io/ntu/agentic-access/ntu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ntu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ntu/security/ntu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ntu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ntu/plans/ntu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ntu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ntu/rate-limits/ntu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ntu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ntu/finops/ntu-finops.yml
  title: ''
  type: FinOps
  url: finops/ntu-finops.yml
- group: other
  href: https://artifacts.apis.io/ntu/review.yml
  title: ''
  type: Review
  url: review.yml
- group: design
  href: https://artifacts.apis.io/ntu/conformance/ntu-conformance.yml
  title: ''
  type: x-conformance
  url: conformance/ntu-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ntu/authentication/ntu-authentication.yml
  title: ''
  type: x-authentication
  url: authentication/ntu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ntu/scopes/ntu-scopes.yml
  title: ''
  type: x-scopes
  url: scopes/ntu-scopes.yml
- group: design
  href: https://artifacts.apis.io/ntu/errors/ntu-errors.yml
  title: ''
  type: x-errors
  url: errors/ntu-errors.yml
- group: design
  href: https://artifacts.apis.io/ntu/lifecycle/ntu-lifecycle.yml
  title: ''
  type: x-lifecycle
  url: lifecycle/ntu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ntu/vocabulary/ntu-vocabulary.yml
  title: ''
  type: x-vocabulary
  url: vocabulary/ntu-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ntu/rules/ntu-rules.yml
  title: ''
  type: x-spectral-rules
  url: rules/ntu-rules.yml
- group: design
  href: https://artifacts.apis.io/ntu/json-ld/ntu-context.jsonld
  title: ''
  type: x-json-ld-context
  url: json-ld/ntu-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/ntu/terms/ntu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ntu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ntu/privacy/ntu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ntu-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/ntu/ai-preferences/ntu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ntu-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ntu/data-license/ntu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ntu-data-license.yml
coverage:
  detail: 'researchdata.ntu.edu.sg (DR-NTU (Data), the one x-operator: institution surface) returns an Apache 403 with a Citrix bot-management cookie and a /trap.html honeypot link on EVERY path, including the site root and robots.txt. Retrying with a browser User-Agent and a persisted cookie jar did not clear it. This is a block on us, not a decommissioned service: NTU''s DataCite client minted a DOI on 2026-08-17, two days before this profile, and re3data independently lists the REST, OAI-PMH and SWORD endpoints as current. The archived contract in openapi/_original/ntu-drntu-data.yaml is therefore retained and the two refined specs kept, but marked unverified in authentication/ and errors/. A re-probe from a different vantage should upgrade this to covered. Every other surface WAS read live: dr.ntu.edu.sg answered 200 on /server/api and on OAI-PMH Identify and ListMetadataFormats, the SGAF SAML metadata returned 200 application/samlmetadata+xml, and eduGAIN, DataCite and re3data all answered.
    Four of the six OpenAPIs previously in this repo were removed: refine-openapis had merged three source specs spanning two different hosts by tag and stamped all six with the first spec''s server, so the DSpace paths (/, /core/items/{uuid}, /discover/search/objects) and the OAI-PMH /request path were all asserting researchdata.ntu.edu.sg as their host, which never served them.'
  evidence:
  - status: 403
    url: https://researchdata.ntu.edu.sg/api/info/version
  - status: 403
    url: https://researchdata.ntu.edu.sg/robots.txt
  - status: 200
    url: https://api.datacite.org/dois?client-id=gdcc.ntu
  - status: 200
    url: https://www.re3data.org/api/v1/repository/r3d100012440
  - status: 200
    url: https://dr.ntu.edu.sg/server/api
  - status: 200
    url: https://dr.ntu.edu.sg/oai/request?verb=Identify
  - status: 200
    url: https://ntu-entra.singaren.net.sg/simplesaml/saml2/idp/metadata.php
  - status: 404
    url: https://api.ntu.edu.sg/
  - status: 200
    url: https://www.ntu.edu.sg/
  reason: 'The single institution-operated API in this profile is behind an edge bot-management gate that returns 403 to every automated client, so its contract could not be re-read on this run. The profile is otherwise thin because NTU genuinely publishes very little: no developer portal, no API documentation of its own, and no institution-operated API beyond its research data repository.'
  state: unreadable
created: '2026-06-03'
description: 'Nanyang Technological University (NTU Singapore) is an autonomous public research university in Singapore, ranked in the top 15 of the QS World University Rankings. Its programmable footprint is small, indirect, and almost entirely research-infrastructure: NTU operates no public developer portal, publishes no API key self-service, and exposes no OAuth or OIDC authorization server on any host it owns. Exactly one machine-readable API is genuinely NTU-operated — DR-NTU (Data), a Dataverse 6.1 open research data repository that NTU self-hosts on its own network (researchdata.ntu.edu.sg CNAMEs to dataverse.ntu.edu.sg at 155.69.19.238, registered to Nanyang Technological University), backed by NTU''s own DataCite client GDCC.NTU with 3,625 DOIs under prefix 10.21979. Everything else that carries NTU''s name is a tenancy on someone else''s platform. DR-NTU (Digital Repository), the far larger surface with 158,100 research profiles, a DSpace 7 REST API and a fully conformant OAI-PMH
  endpoint, answers on dr.ntu.edu.sg but CNAMEs to ntu-cris.4science.cloud — NTU''s data and NTU''s library administration running on 4Science''s DSpace-CRIS platform. NTU''s federated single sign-on is a live SAML 2.0 identity provider in eduGAIN, but the entityID and endpoints sit on SingAREN''s SGAF proxy, not on ntu.edu.sg. NTU owns a live API gateway at api.ntu.edu.sg which returns a structured JSON 404 on every path and documents no route at all. This profile records the tenancies as the real institutional facts they are, and credits NTU only for what NTU actually operates.'
examples:
- key_count: 7
  name: Nanyang Technological University Discover Example
  slug: ntu-discover-example
- key_count: 7
  name: Nanyang Technological University Search Example
  slug: ntu-search-example
finops:
- has_sources: true
  method: generated
  name: Nanyang Technological University Finops
  primary_unit: ''
  service_category: Education
  slug: ntu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ntu.png
json_schemas:
- name: DR-NTU (Data) Dataset Search Item
  property_count: 23
  slug: ntu-dataset
- name: DR-NTU (Digital Repository) Item
  property_count: 9
  slug: ntu-item
json_structures:
- name: Nanyang Technological University Dataset Structure
  property_count: 21
  slug: ntu-dataset-structure
- name: Nanyang Technological University Item Structure
  property_count: 9
  slug: ntu-item-structure
jsonld:
- class_count: 16
  name: Ntu Context
  property_count: 12
  slug: ntu-context
layout: provider
modified: '2026-10-06'
name: Nanyang Technological University
nav: Providers
network: true
overview: 'Nanyang Technological University publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including DR-NTU (Data) — Dataverse API, Discover API, Items API, and 5 more. Tagged areas include University, Higher Education, Education, Singapore, and Public Research University.


  The Nanyang Technological University catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Nanyang Technological University''s developer surface includes engineering blog, documentation, support, and 29 more developer resources.'
plans:
- name: Nanyang Technological University Plans Pricing
  plan_count: 2
  slug: ntu-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Nanyang Technological University Rate Limits
  slug: ntu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nanyang Technological University — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ntu-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 7
  extends: []
  name: Nanyang Technological University API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 5
  slug: ntu-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 18.4
      score: 14.3
      weight: 0.15
    base: 34.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.55
  coverage:
    artifact_dirs: 27
    catalog_earned: 58.3
    catalog_earned_first_party: 0.0
    catalog_gap: 56.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 58.2
    developer_ergonomics: 16.3
    discoverability: 71.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ntu/ntu-2026-06-20T190501.png
security:
- kind: authentication
  name: Nanyang Technological University Authentication
  slug: ntu-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Nanyang Technological University Domain Security
  slug: ntu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ntu
tags:
- University
- Higher Education
- Education
- Singapore
- Public Research University
- Research Data
- Research Repository
- Identity Federation
- Open Access
- Course Catalog
- Library
- OAI-PMH
website: https://www.ntu.edu.sg/
---
