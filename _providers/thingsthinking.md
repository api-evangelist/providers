---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - '{''url'': ''https://www.semantha.de/'', ''status'': 301, ''note'': ''declared website redirects to https://aleph-alpha.com/ — a different registrable domain (semantha.de -> aleph-alpha.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: semantha's standardized RESTful web service for semantic processing of text documents and structured data extraction. Resources are organized under /api (info, domains/{domain}/referencedocuments, set
  name: semantha REST API
  slug: semantha-rest-api
artifact_total: 3
common:
- group: other
  title: Aleph Alpha
  type: ParentCompany
  url: https://apis.io/providers/aleph-alpha/
- group: auth
  href: https://artifacts.apis.io/thingsthinking/security/thingsthinking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thingsthinking-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.semantha.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.semantha.de/experten/
- group: docs
  title: ''
  type: Documentation
  url: https://pypi.org/project/semantha-sdk/
- group: company
  title: ''
  type: Blog
  url: https://www.semantha.de/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.semantha.de/feed/
- group: operate
  title: ''
  type: Support
  url: https://www.semantha.de/contact/
- group: start
  title: ''
  type: SignUp
  url: https://www.semantha.de/request/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.semantha.de/privacy-notice-and-terms-of-use/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.semantha.de/terms-conditions/
- group: build
  href: https://artifacts.apis.io/thingsthinking/packages/thingsthinking-packages.yml
  title: ''
  type: Packages
  url: packages/thingsthinking-packages.yml
- group: build
  href: https://artifacts.apis.io/thingsthinking/packages/thingsthinking-packages.yml
  title: ''
  type: SDKs
  url: packages/thingsthinking-packages.yml
- group: auth
  href: https://artifacts.apis.io/thingsthinking/authentication/thingsthinking-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thingsthinking-authentication.yml
- group: design
  href: https://artifacts.apis.io/thingsthinking/conventions/thingsthinking-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thingsthinking-conventions.yml
- group: design
  href: https://artifacts.apis.io/thingsthinking/conformance/thingsthinking-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thingsthinking-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.semantha.de/data-security/
- group: design
  href: https://artifacts.apis.io/thingsthinking/lifecycle/thingsthinking-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thingsthinking-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/thingsthinking/changelog/thingsthinking-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/thingsthinking-changelog.yml
- group: agent
  href: https://artifacts.apis.io/thingsthinking/llms/thingsthinking-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thingsthinking-llms.txt
created: '2026-07-17'
description: Thingsthinking GmbH is a Karlsruhe, Germany-based semantic AI company and the maker of semantha, an adaptive AI platform for text-driven business processes. semantha applies semantic natural-language understanding to documents and unstructured text for use cases such as contract and document analysis, semantic comparison, enterprise search, requirements and specifications analysis, classification and clustering, ESG report analysis, compliance management, correspondence automation, and risk analysis in underwriting. The platform is delivered as a comprehensive REST API with a first-party Python SDK (semantha-sdk), authenticated via OAuth2 client credentials / OpenID Connect (with a legacy per-domain API key), hosted exclusively in the EU and operated in a GDPR/DSGVO-compliant manner. Thingsthinking was surfaced as a portfolio company of Earlybird and has since been acquired by Aleph Alpha.
image: https://www.semantha.de/wp-content/uploads/cropped-semantha_favicon_wordpress.png
layout: provider
modified: '2026-07-21'
name: Thingsthinking
nav: Providers
network: true
overview: 'Thingsthinking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semantic AI, Natural Language Processing, Document Analysis, and Enterprise Search.


  Thingsthinking''s developer surface includes documentation, engineering blog, support, signup flow, authentication, changelog, and 14 more developer resources.'
random_paper: 33
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 26.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.15
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 27.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thingsthinking/thingsthinking-2026-09-02T163526.png
security:
- kind: authentication
  name: Thingsthinking Authentication
  slug: thingsthinking-authentication
  summary_line: oauth2/openIdConnect/apiKey · 3 schemes
- kind: domain-security
  name: Thingsthinking Domain Security
  slug: thingsthinking-domain-security
  summary_line: DMARC
slug: thingsthinking
tags:
- Company
- Semantic AI
- Natural Language Processing
- Document Analysis
- Enterprise Search
- Contract Analysis
- Text Analytics
- Machine Learning
- Compliance
- REST API
- Germany
website: https://www.semantha.de/
---
