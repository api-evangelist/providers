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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 27.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for SUZURI e‑commerce platform
  name: SUZURI API
  slug: suzuri-api
- baseURL: https://lens.suzuri.jp
  baseurl_source: declared
  description: 'SUZURI API as documented publicly: 34 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SUZURI API
  slug: suzuri-jp-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/suzuri-jp/rules/suzuri-jp-rules.yml
  title: ''
  type: Spectral
  url: rules/suzuri-jp-rules.yml
- group: design
  href: https://artifacts.apis.io/suzuri-jp/json-ld/suzuri-jp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/suzuri-jp-context.jsonld
- group: design
  href: https://artifacts.apis.io/suzuri-jp/vocabulary/suzuri-jp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/suzuri-jp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/suzuri-jp/data-model/suzuri-jp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/suzuri-jp-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://pepabo.com/contact/vulnerability-reporting/
- group: design
  href: https://artifacts.apis.io/suzuri-jp/conformance/suzuri-jp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/suzuri-jp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/suzuri-jp/llms/suzuri-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/suzuri-jp-llms.txt
- group: auth
  href: https://artifacts.apis.io/suzuri-jp/well-known/suzuri-jp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suzuri-jp-security.txt
- group: auth
  href: https://artifacts.apis.io/suzuri-jp/well-known/suzuri-jp-pepabo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suzuri-jp-pepabo-security.txt
- group: auth
  href: https://artifacts.apis.io/suzuri-jp/well-known/suzuri-jp-novelty-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/suzuri-jp-novelty-security.txt
- group: agent
  href: https://artifacts.apis.io/suzuri-jp/well-known/suzuri-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/suzuri-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/suzuri-jp/hosts/suzuri-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/suzuri-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/suzuri-jp/vendors/suzuri-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/suzuri-jp-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://suzuri.jp/media
- group: start
  title: ''
  type: Login
  url: https://suzuri.jp/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/suzuri
- group: auth
  href: https://artifacts.apis.io/suzuri-jp/security/suzuri-jp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/suzuri-jp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/suzuri-jp/security/suzuri-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/suzuri-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://suzuri.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://suzuri.jp/developer/documentation/v1
- group: start
  title: ''
  type: DeveloperPortal
  url: https://suzuri.jp/developer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://suzuri.jp/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pepabo.com/company/privacy/
coverage:
  checked: '2026-11-25'
  detail: Developer documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://suzuri.jp/developer
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: SUZURI is a Japanese e‑commerce platform that enables creators to easily design, produce, and sell original merchandise such as T‑shirts, phone cases, and other items. Powered by GMO Pepabo, it supports over 1.5 million members and more than 19 million items sold, catering to video creators, YouTubers, and influencers seeking fan‑goods. The service offers a web‑based storefront, integrated payment options, and worldwide shipping, allowing creators to monetize their designs without handling inventory.
image: https://dijsur42hqnz1.cloudfront.net/assets/common/ogimage-014b371b56ab6282f7bb43b5cc4d9f29dda23c11fa12ffef56f1923651caca11.png
json_schemas:
- name: DeleteProfilesHeaders10PngResponse
  property_count: 2
  slug: suzuri-jp-delete-profiles-headers10-png-response
- name: GetUsersAvatars7PngResponse
  property_count: 9
  slug: suzuri-jp-get-users-avatars7-png-response
- name: GetV3WidthXHeightTShirtSizeColorAngleFilepathAdjustmentExtRe
  property_count: 21
  slug: suzuri-jp-get-v3-width-xheight-tshirt-size-color-angle-filepath-adjustment-ext-re
- name: PostQa9Jpdgnoc8Ov98S1C4S5Ejj500JpgRequest
  property_count: 5
  slug: suzuri-jp-post-qa9-jpdgnoc8-ov98-s1-c4-s5-ejj500-jpg-request
- name: PostQa9Jpdgnoc8Ov98S1C4S5Ejj500JpgResponse
  property_count: 13
  slug: suzuri-jp-post-qa9-jpdgnoc8-ov98-s1-c4-s5-ejj500-jpg-response
- name: PutUsersAvatars7PngResponse
  property_count: 13
  slug: suzuri-jp-put-users-avatars7-png-response
jsonld:
- class_count: 41
  name: Suzuri Jp Context
  property_count: 65
  slug: suzuri-jp-context
layout: provider
modified: '2026-11-25'
name: SUZURI
nav: Providers
network: true
overview: 'SUZURI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Creator Platform, Merchandise, and Japanese.


  The SUZURI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SUZURI''s developer surface includes documentation and 22 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SUZURI API Rules
  rule_count: 40
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 2
  slug: suzuri-jp-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 28.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.44
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SUZURI Domain Security
  slug: suzuri-jp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SUZURI Vulnerability Disclosure
  slug: suzuri-jp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: suzuri-jp
tags:
- E-Commerce
- Creator Platform
- Merchandise
- Japanese
website: https://suzuri.jp/
---
