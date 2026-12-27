---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: 'NTNU runs its own Open Journal Systems installation, "NTNU Open Access Journals", on its own registrable domain at www.ntnu.no/ojs, publishing sixteen journals including Nordic Journal of Science and '
  name: NTNU Open Access Journals OAI-PMH
  slug: ojs-oai
- description: api.ntnu.no is an NTNU-operated API gateway serving internal and partner integrations. It is live and institution-run — responses carry NTNU's own X-TIA-Processed-by frontend-auth header — but every r
  name: NTNU API Gateway (api.ntnu.no)
  slug: api-ntnu
- description: Cristin is Norway's national Current Research Information System, operated by Sikt (the Norwegian Agency for Shared Services in Education and Research) on behalf of every participating institution. NT
  name: Cristin Research Information API (NTNU institution 194)
  slug: cristin
- description: 'Nasjonalt vitenarkiv (NVA) is the Sikt-operated national open research archive that absorbed NTNU''s institutional repository — ntnuopen.ntnu.no now redirects to nva.sikt.no. NTNU deposits into it and '
  name: NVA National Research Archive (NTNU Open successor)
  slug: nva
- description: NTNU's research data is deposited into the "NTNU – Norwegian University of Science and Technology" collection (alias "ntnu") of DataverseNO, the Norwegian national research-data repository operated by
  name: DataverseNO — NTNU Research Data Collection
  slug: dataverseno
- description: 'TP (Timeplan) is the timetable, room-booking and course-activity system NTNU uses, hosted on the shared educloud.no platform at tp.educloud.no/ntnu. The /ntnu/ws/ web-service path is live and returns '
  name: TP Timetable Web Service (NTNU instance)
  slug: tp
- description: 'NTNU authenticates through Feide, the Norwegian national identity federation operated by Sikt, with Dataporten providing OAuth2 / OpenID Connect and SAML single sign-on. NTNU does not publish its own '
  name: Feide / Dataporten Identity Federation (NTNU membership)
  slug: feide
artifact_total: 12
common:
- group: company
  title: ''
  type: Website
  url: https://www.ntnu.edu/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EECS-NTNU
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/school/ntnu/
- group: company
  title: ''
  type: Blog
  url: https://nyheter.ntnu.no/en/feed/
- group: auth
  title: ''
  type: Authentication
  url: https://docs.feide.no/
- group: auth
  title: ''
  type: SecurityTxt
  url: https://www.ntnu.no/.well-known/security.txt
- group: other
  title: ''
  type: IdentityFederation
  url: https://metadata.feide.no/feide-edugain-metadata.xml
- group: other
  title: ''
  type: OpenData
  url: https://data.ntnu.no/
- group: other
  title: ''
  type: ResearchRepository
  url: https://dataverse.no/dataverse/ntnu
- group: other
  title: ''
  type: ResearchRepository
  url: https://nva.sikt.no/
- group: learn
  title: ''
  type: CourseCatalog
  url: https://www.ntnu.no/studier/emner
- group: other
  title: ''
  type: ResearchComputing
  url: https://www.hpc.ntnu.no/
- group: other
  title: ''
  type: AIPolicy
  url: https://i.ntnu.no/wiki/-/wiki/English/Use+of+ICT+tools+with+generative+artificial+intelligence+at+NTNU+-+policy
- group: build
  title: ''
  type: AITooling
  url: https://i.ntnu.no/en/ki-for-ansatte
- group: design
  href: https://artifacts.apis.io/ntnu/conformance/ntnu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ntnu-conformance.yml
- group: auth
  href: https://artifacts.apis.io/ntnu/security/ntnu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ntnu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ntnu/security/ntnu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ntnu-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ntnu/plans/ntnu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ntnu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ntnu/rate-limits/ntnu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ntnu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ntnu/finops/ntnu-finops.yml
  title: ''
  type: FinOps
  url: finops/ntnu-finops.yml
- group: other
  href: https://artifacts.apis.io/ntnu/review.yml
  title: ''
  type: Review
  url: review.yml
- group: docs
  href: https://artifacts.apis.io/ntnu/ai-preferences/ntnu-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ntnu-ai-preferences.yml
coverage:
  checked: '2026-08-30'
  detail: 'NTNU publishes no API contract of its own — no OpenAPI, AsyncAPI, GraphQL schema, llms.txt or developer portal exists on any NTNU host (www.ntnu.no/llms.txt 404, developer.ntnu.no does not resolve). It does operate a real API gateway at api.ntnu.no, but every path on it, including /docs, /openapi.json and /status, redirects to Feide OAuth and serves the same account-chooser page, so no contract, scope list or reference could be read without an institutional account. The one institution-operated surface that is openly callable is the OAI-PMH interface of NTNU Open Access Journals at www.ntnu.no/ojs, which was fully probed and is recorded as an API. All remaining programmable footprint is tenant: DataverseNO (UiT), Cristin and NVA (Sikt), TP (educloud.no) and Feide (Sikt). This profile is thin because NTNU''s own API surface is behind a national identity federation, not because it was unreachable.'
  evidence:
  - status: 200
    url: https://www.ntnu.no/ojs/index.php/index/oai?verb=Identify
  - status: 200
    url: https://www.ntnu.no/ojs/index.php/index/oai?verb=ListMetadataFormats
  - status: 200
    url: https://www.ntnu.no/ojs/index.php/index/oai?verb=ListSets
  - status: 200
    url: https://api.ntnu.no/
  - status: 200
    url: https://api.ntnu.no/openapi.json
  - status: 200
    url: https://www.ntnu.no/.well-known/security.txt
  - status: 404
    url: https://www.ntnu.no/llms.txt
  - status: 0
    url: https://developer.ntnu.no/
  - status: 200
    url: https://dataverse.no/api/dataverses/ntnu
  - status: 200
    url: https://api.cristin.no/v2/institutions/194
  - status: 403
    url: https://api.nva.unit.no/
  - status: 403
    url: https://tp.educloud.no/ntnu/ws/
  reason: auth-required
  state: gated
created: '2026-06-03'
description: 'The Norwegian University of Science and Technology (NTNU) is Norway''s largest university, headquartered in Trondheim with campuses in Gjovik and Alesund. NTNU operates no consolidated institutional developer portal and publishes no OpenAPI, AsyncAPI or other machine-readable API contract of its own. Its one openly callable, institution-operated surface is the OAI-PMH interface of NTNU Open Access Journals at www.ntnu.no/ojs, which answers Identify, ListMetadataFormats and ListSets over sixteen NTNU-published journals. NTNU also runs an institutional API gateway at api.ntnu.no, but every path on it is behind Feide OAuth and no public documentation, contract or scope list is served without an institutional account. Everything else that looks programmable under NTNU''s name is operated by somebody else and entered here as a tenant relationship, not as NTNU engineering: research data in the NTNU collection of DataverseNO (run by UiT The Arctic University of Norway on Dataverse
  software), research information in Cristin and the national research archive NVA (both run by Sikt), timetables in TP on educloud.no, identity in the Feide federation where NTNU exists as the scope ntnu.no on Sikt''s national IdP rather than as its own eduGAIN entity, and teaching in a hosted Canvas tenant. This repo previously carried 35 OpenAPI files and 87 derived artifacts that were splits of the generic Dataverse 6.6 product contract; they were the vendor''s, not NTNU''s, and have been removed.'
finops:
- has_sources: true
  method: generated
  name: Norwegian University of Science and Technology Finops
  primary_unit: ''
  service_category: Education
  slug: ntnu-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ntnu.png
layout: provider
modified: '2026-09-16'
name: Norwegian University of Science and Technology
nav: Providers
network: true
overview: 'Norwegian University of Science and Technology is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Higher Education, University, Research, and Research Data.


  Norwegian University of Science and Technology''s developer surface includes engineering blog, authentication, and 20 more developer resources.'
plans:
- name: Norwegian University of Science and Technology Plans Pricing
  plan_count: 2
  slug: ntnu-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Norwegian University of Science and Technology Rate Limits
  slug: ntnu-rate-limits
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 18.4
      score: 30.9
      weight: 0.15
    base: 19.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 5.2
    developer_ergonomics: 20.9
    discoverability: 82.1
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 21.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ntnu/ntnu-2026-06-20T190500.png
security:
- kind: domain-security
  name: Norwegian University of Science and Technology Domain Security
  slug: ntnu-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Norwegian University of Science and Technology Vulnerability Disclosure
  slug: ntnu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ntnu
tags:
- Education
- Higher Education
- University
- Research
- Research Data
- Open Access
- Open Data
- Identity
- Course Catalog
- Norway
- Scandinavia
- Identity Federation
website: https://www.ntnu.edu/
---
