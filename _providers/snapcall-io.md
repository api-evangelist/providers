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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: SnapCall API provides endpoints for visual AI analysis and integrations. Documentation is at https://developer.snapcall.io/home.
  name: SnapCall API
  slug: snapcall-api
- baseURL: https://media.snapcall.io
  baseurl_source: declared
  description: 'SnapCall API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SnapCall API
  slug: snapcall-io-api
artifact_total: 7
common:
- group: operate
  title: ''
  type: Support
  url: https://help.snapcall.io/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.snapcall.io/en/collections/11977301-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developer.snapcall.io/
- group: design
  href: https://artifacts.apis.io/snapcall-io/rules/snapcall-io-rules.yml
  title: ''
  type: Spectral
  url: rules/snapcall-io-rules.yml
- group: design
  href: https://artifacts.apis.io/snapcall-io/json-ld/snapcall-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snapcall-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/snapcall-io/vocabulary/snapcall-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snapcall-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snapcall-io/data-model/snapcall-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snapcall-io-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.snapcall.io/
- group: design
  href: https://artifacts.apis.io/snapcall-io/conformance/snapcall-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snapcall-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snapcall-io/llms/snapcall-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapcall-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/snapcall-io/well-known/snapcall-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snapcall-io-help-security.txt
- group: agent
  href: https://artifacts.apis.io/snapcall-io/well-known/snapcall-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snapcall-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/snapcall-io/hosts/snapcall-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snapcall-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/snapcall-io/vendors/snapcall-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snapcall-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/snapcall-io/packages/snapcall-io-packages.yml
  title: ''
  type: SDKs
  url: packages/snapcall-io-packages.yml
- group: build
  href: https://artifacts.apis.io/snapcall-io/packages/snapcall-io-packages.yml
  title: ''
  type: Packages
  url: packages/snapcall-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.snapcall.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.snapcall.io/home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snapcall
- group: auth
  href: https://artifacts.apis.io/snapcall-io/security/snapcall-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/snapcall-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/snapcall-io/security/snapcall-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapcall-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snapcall.io/
- group: company
  title: ''
  type: Blog
  url: https://snapcall.io/ressources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://snapcall.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snapcall.io/terms-and-conditions
coverage:
  checked: '2026-11-25'
  detail: Developer portal pages are rendered via JavaScript and no machine‑readable OpenAPI spec is publicly available.
  evidence:
  - status: 200
    url: https://developer.snapcall.io/home
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: SnapCall provides a Visual AI platform that automatically analyzes customer visual content such as images, PDFs, and videos, extracting data and triggering actions in support tools. The service offers AI‑powered agents, customizable workflows, and integrations with major CRMs, helping businesses automate ticket handling, reduce manual effort, and improve resolution rates while complying with SOC 2, HIPAA, and GDPR standards.
image: https://framerusercontent.com/images/ci0jZ1fEVGEN99MH1ro2GpynGI.png
json_schemas:
- name: PostRequestRequest
  property_count: 4
  slug: snapcall-io-post-request-request
jsonld:
- class_count: 1
  name: Snapcall Io Context
  property_count: 4
  slug: snapcall-io-context
layout: provider
modified: '2026-11-24'
name: SnapCall
nav: Providers
network: true
overview: 'SnapCall is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Visual AI, Customer Support Automation, CRM Integration, and Enterprise Security.


  The SnapCall catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SnapCall''s developer surface includes support, getting-started guide, documentation, engineering blog, pricing, and 20 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SnapCall API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: snapcall-io-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 34.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.49
  coverage:
    artifact_dirs: 19
    catalog_earned: 43.2
    catalog_earned_first_party: 0.0
    catalog_gap: 71.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 21.0
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SnapCall Domain Security
  slug: snapcall-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SnapCall Trust Center
  slug: snapcall-io-trust-center
  summary_line: SOC 2, HIPAA
slug: snapcall-io
tags:
- Visual AI
- Customer Support Automation
- CRM Integration
- Enterprise Security
website: https://snapcall.io/
---
