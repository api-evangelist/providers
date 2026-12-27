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
    cli: quarter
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
- baseURL: https://api.amazonalexa.com
  baseurl_source: declared
  description: 'Amazon Alexa API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Amazon Alexa API
  slug: amazon-alexa-api
artifact_total: 7
common:
- group: docs
  title: ''
  type: APIReference
  url: https://developer.amazon.com/en-US/docs/alexa/reference/optional-interfaces.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.amazon.com/
- group: design
  href: https://artifacts.apis.io/amazon-alexa/rules/amazon-alexa-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-alexa-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-alexa/json-ld/amazon-alexa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-alexa-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-alexa/vocabulary/amazon-alexa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-alexa-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/amazon-alexa/data-model/amazon-alexa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-alexa-data-model.yml
- group: build
  href: https://artifacts.apis.io/amazon-alexa/cli/amazon-alexa-cli.yml
  title: ''
  type: CLI
  url: cli/amazon-alexa-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/amazonvrp
- group: design
  href: https://artifacts.apis.io/amazon-alexa/conformance/amazon-alexa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-alexa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-alexa/llms/amazon-alexa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-alexa-llms.txt
- group: auth
  href: https://artifacts.apis.io/amazon-alexa/well-known/amazon-alexa-aws-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amazon-alexa-aws-security.txt
- group: agent
  href: https://artifacts.apis.io/amazon-alexa/well-known/amazon-alexa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-alexa-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-alexa/hosts/amazon-alexa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-alexa-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-alexa/vendors/amazon-alexa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-alexa-vendors.yml
- group: build
  href: https://artifacts.apis.io/amazon-alexa/packages/amazon-alexa-packages.yml
  title: ''
  type: SDKs
  url: packages/amazon-alexa-packages.yml
- group: build
  href: https://artifacts.apis.io/amazon-alexa/packages/amazon-alexa-packages.yml
  title: ''
  type: Packages
  url: packages/amazon-alexa-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.amazon.com/terms-and-agreements
- group: start
  title: ''
  type: Sandbox
  url: https://console.aws.amazon.com/console/home
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmazonAppDev
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.amazon.com/alexa/devices/connected-devices/whats-new
- group: auth
  href: https://artifacts.apis.io/amazon-alexa/security/amazon-alexa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/amazon-alexa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/amazon-alexa/security/amazon-alexa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-alexa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.amazon.com/alexa
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/alexa
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.amazon.com/en-US/docs/alexa/ask-overviews/what-is-the-alexa-skills-kit.html
- group: operate
  title: ''
  type: Support
  url: https://developer.amazon.com/en-US/docs/alexa/documentation-home.html
coverage:
  checked: '2026-11-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite public documentation.
  evidence:
  - status: 404
    url: https://developer.amazon.com/openapi.json
  - status: 403
    url: https://api.amazon.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Amazon Alexa is Amazon’s voice‑assistant platform that enables developers to build voice‑enabled experiences for a wide range of devices, including Echo speakers, Fire TV, and third‑party hardware. The Alexa Developer portal provides documentation, APIs, SDKs, and tools for creating skills, smart‑home integrations, and Alexa‑enabled products, supporting both consumer and enterprise use cases.
image: https://dhhmpfovkf2ub.cloudfront.net/en-US/alexa.thumb.800.480.png?ck=1784740651
json_schemas:
- name: GetResourceResponse
  property_count: 3
  slug: amazon-alexa-get-resource-response
- name: GetV1SkillsSkillidStatusResponse
  property_count: 1
  slug: amazon-alexa-get-v1-skills-skillid-status-response
jsonld:
- class_count: 2
  name: Amazon Alexa Context
  property_count: 4
  slug: amazon-alexa-context
layout: provider
modified: '2026-11-16'
name: Amazon Alexa
nav: Providers
network: true
overview: 'Amazon Alexa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Voice Assistant, Cloud, IoT, Smart Home, and Developer Platform.


  The Amazon Alexa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amazon Alexa''s developer surface includes API reference, documentation, CLI, sandbox, changelog, getting-started guide, support, and 19 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Amazon Alexa API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: amazon-alexa-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 36.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 22.6
    developer_ergonomics: 65.1
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amazon-alexa/amazon-alexa-2026-12-08T192100.png
security:
- kind: domain-security
  name: Amazon Alexa Domain Security
  slug: amazon-alexa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Amazon Alexa Vulnerability Disclosure
  slug: amazon-alexa-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: amazon-alexa
tags:
- Voice Assistant
- Cloud
- IoT
- Smart Home
- Developer Platform
website: https://developer.amazon.com/alexa
---
