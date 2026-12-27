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
    operation_distinctiveness: distinct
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
  score: 15.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Sensory's TrulyNatural SDK, covering C, Java, Python, JavaScript bindings and command‑line tools.
  name: Sensory API
  slug: sensory-api
- description: Sensory API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Sensory API
  slug: sensory4-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/sensory4/rules/sensory4-rules.yml
  title: ''
  type: Spectral
  url: rules/sensory4-rules.yml
- group: design
  href: https://artifacts.apis.io/sensory4/json-ld/sensory4-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sensory4-context.jsonld
- group: design
  href: https://artifacts.apis.io/sensory4/vocabulary/sensory4-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sensory4-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sensory4/data-model/sensory4-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sensory4-data-model.yml
- group: build
  href: https://artifacts.apis.io/sensory4/cli/sensory4-cli.yml
  title: ''
  type: CLI
  url: cli/sensory4-cli.yml
- group: operate
  href: https://artifacts.apis.io/sensory4/changelog/sensory4-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sensory4-changelog.yml
- group: design
  href: https://artifacts.apis.io/sensory4/conformance/sensory4-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sensory4-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sensory4/llms/sensory4-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sensory4-llms.txt
- group: other
  href: https://artifacts.apis.io/sensory4/hosts/sensory4-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sensory4-hosts.yml
- group: other
  href: https://artifacts.apis.io/sensory4/vendors/sensory4-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sensory4-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sensory.com/tos/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sensory.com/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://doc.sensory.com/tnl/7.10/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.sensory.com/
- group: auth
  href: https://artifacts.apis.io/sensory4/security/sensory4-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sensory4-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sensory4/security/sensory4-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sensory4-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sensory.com
- group: company
  title: ''
  type: Blog
  url: https://sensory.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sensory.com/privacy-policy/
- group: company
  title: ''
  type: AboutUs
  url: https://sensory.com/about-us/
- group: company
  title: ''
  type: Careers
  url: https://sensory.com/careers/
- group: operate
  title: ''
  type: ContactUs
  url: https://sensory.com/contact-us/
coverage:
  checked: '2026-12-24'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: timeout
    url: https://api.sensory.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Sensory4, operating under the brand Sensory, provides high‑accuracy, low‑power on‑device AI solutions for voice, sound, and biometrics. Founded in 1994, the company offers wake‑word detection, speech‑to‑text, speaker verification, and other AI capabilities that run directly on embedded hardware, enabling privacy‑preserving applications across automotive, consumer electronics, healthcare, and enterprise markets. Their technology powers smart assistants, secure voice authentication, and custom audio analytics without needing cloud connectivity.
image: https://sensory.com/wp-content/uploads/2025/11/about-sensory-img.png
json_schemas:
- name: PostClientNewRequest
  property_count: 2
  slug: sensory4-post-client-new-request
- name: PostClientNewResponse
  property_count: 1
  slug: sensory4-post-client-new-response
jsonld:
- class_count: 2
  name: Sensory4 Context
  property_count: 2
  slug: sensory4-context
layout: provider
modified: '2026-12-21'
name: Sensory
nav: Providers
network: true
overview: 'Sensory is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice, Biometrics, and Embedded.


  The Sensory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sensory''s developer surface includes CLI, changelog, getting-started guide, documentation, engineering blog, and 17 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Sensory API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: sensory4-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 17.9
      score: 17.0
      weight: 0.15
    base: 27.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.45
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 21.1
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sensory Domain Security
  slug: sensory4-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Sensory Trust Center
  slug: sensory4-trust-center
  summary_line: trust center published
slug: sensory4
tags:
- Company
- Artificial Intelligence
- Voice
- Biometrics
- Embedded
website: https://sensory.com
---
