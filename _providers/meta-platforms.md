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
    consent_identity: deployed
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
  score: 16.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://developers.meta.com
  baseurl_source: declared
  description: Meta Platforms API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Meta Platforms API
  slug: meta-platforms-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/meta-platforms/rules/meta-platforms-rules.yml
  title: ''
  type: Spectral
  url: rules/meta-platforms-rules.yml
- group: design
  href: https://artifacts.apis.io/meta-platforms/vocabulary/meta-platforms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meta-platforms-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://about.meta.com/security/vulnerability-disclosure-policy
- group: design
  href: https://artifacts.apis.io/meta-platforms/conformance/meta-platforms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meta-platforms-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meta-platforms/llms/meta-platforms-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meta-platforms-llms.txt
- group: agent
  href: https://artifacts.apis.io/meta-platforms/well-known/meta-platforms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meta-platforms-well-known.yml
- group: other
  href: https://artifacts.apis.io/meta-platforms/hosts/meta-platforms-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meta-platforms-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developer.meta.com/
- group: auth
  href: https://artifacts.apis.io/meta-platforms/security/meta-platforms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meta-platforms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meta-platforms/security/meta-platforms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meta-platforms-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/meta
- group: company
  title: ''
  type: Website
  url: https://www.meta.com
- group: agent
  title: ''
  type: LlmsText
  url: https://meta-platforms.com/llms.txt
coverage:
  checked: '2026-12-20'
  detail: The provider's documentation pages return HTML without any OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://meta-platforms.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-24'
description: Meta Platforms is a multinational technology conglomerate that builds technologies that help people connect, find communities, and grow businesses, including Facebook, Instagram, WhatsApp, Messenger, and Reality Labs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meta-platforms.png
layout: provider
modified: '2026-04-28'
name: Meta Platforms
nav: Providers
network: true
overview: 'Meta Platforms is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Meta, Social Media, Messaging, Reality Labs, and Technology.


  The Meta Platforms catalog on APIs.io includes 1 Spectral governance ruleset.


  Meta Platforms'' developer surface includes documentation and 12 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Meta Platforms API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: meta-platforms-rules
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    base: 16.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.87
  coverage:
    artifact_dirs: 14
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 13.5
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 3.4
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
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meta-platforms/meta-platforms-2026-06-20T185237.png
security:
- kind: domain-security
  name: Meta Platforms Domain Security
  slug: meta-platforms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Meta Platforms Vulnerability Disclosure
  slug: meta-platforms-vulnerability-disclosure
  summary_line: security.txt
slug: meta-platforms
tags:
- Meta
- Social Media
- Messaging
- Reality Labs
- Technology
website: https://www.meta.com
---
