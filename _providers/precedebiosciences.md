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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.lever.co
  baseurl_source: declared
  description: Precede Biosciences API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Precede Biosciences API
  slug: precedebiosciences-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/precedebiosciences/rules/precedebiosciences-rules.yml
  title: ''
  type: Spectral
  url: rules/precedebiosciences-rules.yml
- group: design
  href: https://artifacts.apis.io/precedebiosciences/json-ld/precedebiosciences-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/precedebiosciences-context.jsonld
- group: design
  href: https://artifacts.apis.io/precedebiosciences/vocabulary/precedebiosciences-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/precedebiosciences-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/precedebiosciences/data-model/precedebiosciences-data-model.yml
  title: ''
  type: DataModel
  url: data-model/precedebiosciences-data-model.yml
- group: design
  href: https://artifacts.apis.io/precedebiosciences/conformance/precedebiosciences-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precedebiosciences-conformance.yml
- group: other
  href: https://artifacts.apis.io/precedebiosciences/hosts/precedebiosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/precedebiosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/precedebiosciences/vendors/precedebiosciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/precedebiosciences-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.lever.co/
- group: auth
  href: https://artifacts.apis.io/precedebiosciences/security/precedebiosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precedebiosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.precede.bio/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.precede.bio/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.precede.bio/cookie-policy/
- group: company
  title: ''
  type: Careers
  url: https://jobs.lever.co/precede
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/precedebiosciences/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Precede_Bio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCzPNdtdpYa68IYKG_BnlbIw
coverage:
  checked: '2026-12-24'
  detail: Precede Biosciences' WordPress site (www.precede.bio) exposes only three pages in its sitemap (home, privacy, cookie policy), links no API, docs or developer portal, and no contract was found on www.precede.bio or api.precede.bio; the only developer hosts it links (developer/hire.lever.co) belong to its careers vendor Lever.
  evidence:
  - status: 200
    url: https://www.precede.bio/
  - status: 200
    url: https://www.precede.bio/page-sitemap.xml
  - note: WordPress CMS REST root, not an API product
    status: 403
    url: https://www.precede.bio/wp-json/
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Precede Biosciences (Precede Bio) is a precision diagnostics and data company that decodes genome-wide transcriptional biology from a simple blood draw, using a comprehensive epigenomics approach to cell-free DNA in plasma combined with proprietary machine learning. It partners with drug developers to reveal mechanisms of response and resistance and inform patient selection, delivering its platform through Precede Bio Insight (longitudinal genome-wide profiling) and Precede Bio Dx (non-invasive patient selection in clinical trials). No public API, developer portal or API documentation was found on its website.
image: https://www.precede.bio/wp-content/uploads/2026/06/Precede-Circles-16-4-min.webp
json_schemas:
- name: GetPostingsPostingResponse
  property_count: 18
  slug: precedebiosciences-get-postings-posting-response
- name: PostRequest
  property_count: 12
  slug: precedebiosciences-post-request
- name: PostResponse
  property_count: 18
  slug: precedebiosciences-post-response
- name: PostV1RequisitionsResponse
  property_count: 20
  slug: precedebiosciences-post-v1-requisitions-response
- name: PostV1Uploads083D56Ef40C6483A955120Ece8C4E776ResumePdfReques
  property_count: 5
  slug: precedebiosciences-post-v1-uploads083-d56-ef40-c6483-a955120-ece8-c4-e776-resume-pdf-reques
- name: PutV1RequisitionsD918C5E654Cf4247A0548A02D575B993Response
  property_count: 22
  slug: precedebiosciences-put-v1-requisitions-d918-c5-e654-cf4247-a0548-a02-d575-b993-response
jsonld:
- class_count: 120
  name: Precedebiosciences Context
  property_count: 110
  slug: precedebiosciences-context
layout: provider
modified: '2026-12-24'
name: Precede Biosciences
nav: Providers
network: true
overview: 'Precede Biosciences is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Precision Medicine, Liquid Biopsy, and Diagnostics.


  The Precede Biosciences catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Precede Biosciences'' developer surface includes documentation, YouTube channel, and 14 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Precede Biosciences API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 4
  slug: precedebiosciences-rules
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 20.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.82
  coverage:
    artifact_dirs: 16
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Precede Biosciences Domain Security
  slug: precedebiosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: precedebiosciences
tags:
- Company
- Biotechnology
- Precision Medicine
- Liquid Biopsy
- Diagnostics
- Epigenomics
- Oncology
website: https://www.precede.bio/
---
