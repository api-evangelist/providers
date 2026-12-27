---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic interface for file conversion services.
  name: File Convert Online API
  slug: file-convert-online-api
- baseURL: https://file-convert.online
  baseurl_source: declared
  description: 'Programmatic interface for file conversion at file-convert.online. Covers the full agent workflow: discover formats, upload a source file, start a conversion, poll for completion, and download the res'
  name: File Convert Online — Public Agent API Mcp API
  slug: file-convert-online-public-agent-api-mcp-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/file-convert-online/rules/file-convert-online-rules.yml
  title: ''
  type: Spectral
  url: rules/file-convert-online-rules.yml
- group: design
  href: https://artifacts.apis.io/file-convert-online/json-ld/file-convert-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/file-convert-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/file-convert-online/vocabulary/file-convert-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/file-convert-online-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/file-convert-online/conformance/file-convert-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/file-convert-online-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/file-convert-online/plans/file-convert-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/file-convert-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/file-convert-online/data-model/file-convert-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/file-convert-online-data-model.yml
- group: auth
  href: https://artifacts.apis.io/file-convert-online/authentication/file-convert-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/file-convert-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/file-convert-online/errors/file-convert-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/file-convert-online-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/file-convert-online/llms/file-convert-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/file-convert-online-llms.txt
- group: other
  href: https://artifacts.apis.io/file-convert-online/hosts/file-convert-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/file-convert-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/file-convert-online/vendors/file-convert-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/file-convert-online-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://file-convert.online/blog/file-convert-mcp-server-quickstart
- group: auth
  href: https://artifacts.apis.io/file-convert-online/security/file-convert-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/file-convert-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://file-convert.online/
- group: docs
  title: ''
  type: Documentation
  url: https://file-convert.online/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://file-convert.online/pricing
- group: company
  title: ''
  type: Blog
  url: https://file-convert.online/blog
- group: operate
  title: ''
  type: Support
  url: https://file-convert.online/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://file-convert.online/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://file-convert.online/privacy
- group: start
  title: ''
  type: SignUp
  url: https://file-convert.online/register
- group: start
  title: ''
  type: Login
  url: https://file-convert.online/login
created: '2026-11-07'
description: FileConvert provides a free online file conversion service supporting audio, video, images, documents, archives, and ebooks. It offers fast, secure, and easy-to-use conversion without registration, emphasizing privacy and speed. The platform is accessible via a web interface and aims to serve both casual users and professionals needing quick format changes.
image: https://file-convert.online/images/file-convert-online-logo-template-3.jpg
json_schemas:
- name: ConversionDTO
  property_count: 16
  slug: file-convert-online-conversion-dto
- name: ConversionRequest
  property_count: 6
  slug: file-convert-online-conversion-request
- name: Effect
  property_count: 6
  slug: file-convert-online-effect
- name: Envelope
  property_count: 3
  slug: file-convert-online-envelope
- name: FileDTO
  property_count: 8
  slug: file-convert-online-file-dto
- name: FileFormat
  property_count: 5
  slug: file-convert-online-file-format
jsonld:
- class_count: 15
  name: File Convert Online Context
  property_count: 35
  slug: file-convert-online-context
layout: provider
modified: '2026-11-07'
name: FileConvert
nav: Providers
network: true
overview: 'FileConvert publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including File Convert Online — Public Agent API Mcp API, and 1 more. Tagged areas include Company, File Conversion, Free, Online, and Utility.


  The FileConvert catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FileConvert''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, signup flow, and 15 more developer resources.'
plans:
- name: FileConvert Plans Pricing
  plan_count: 3
  slug: file-convert-online-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: FileConvert API Rules
  rule_count: 68
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 4
  slug: file-convert-online-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 13.2
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.51
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FileConvert Authentication
  slug: file-convert-online-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FileConvert Domain Security
  slug: file-convert-online-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: file-convert-online
tags:
- Company
- File Conversion
- Free
- Online
- Utility
- Converter
website: https://file-convert.online/
---
