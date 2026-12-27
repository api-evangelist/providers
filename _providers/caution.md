---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
  score: 24.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Technical reference documentation for Caution's verifiable compute platform.
  name: Caution API
  slug: caution-api-2
- baseURL: https://git.caution.co
  baseurl_source: declared
  description: Caution API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Caution API
  slug: caution-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/caution/plans/caution-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/caution-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/caution/rules/caution-rules.yml
  title: ''
  type: Spectral
  url: rules/caution-rules.yml
- group: design
  href: https://artifacts.apis.io/caution/json-ld/caution-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/caution-context.jsonld
- group: design
  href: https://artifacts.apis.io/caution/vocabulary/caution-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/caution-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/caution/data-model/caution-data-model.yml
  title: ''
  type: DataModel
  url: data-model/caution-data-model.yml
- group: build
  href: https://artifacts.apis.io/caution/cli/caution-cli.yml
  title: ''
  type: CLI
  url: cli/caution-cli.yml
- group: auth
  href: https://artifacts.apis.io/caution/security/caution-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/caution-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/caution/conformance/caution-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caution-conformance.yml
- group: agent
  href: https://artifacts.apis.io/caution/llms/caution-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caution-llms.txt
- group: auth
  href: https://artifacts.apis.io/caution/well-known/caution-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/caution-security.txt
- group: auth
  href: https://artifacts.apis.io/caution/well-known/caution-git-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/caution-git-security.txt
- group: agent
  href: https://artifacts.apis.io/caution/well-known/caution-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caution-well-known.yml
- group: other
  href: https://artifacts.apis.io/caution/hosts/caution-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caution-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caution.co/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caution.co/privacy.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.caution.co/quickstart/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.caution.co/releases/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.caution.co/reference/
- group: auth
  href: https://artifacts.apis.io/caution/security/caution-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/caution-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/caution/security/caution-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caution-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caution.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.caution.co/
- group: company
  title: ''
  type: Blog
  url: https://caution.co/blog.html
- group: commercial
  title: ''
  type: Pricing
  url: https://caution.co/pricing.html
- group: operate
  title: ''
  type: Support
  url: https://caution.co/contact.html
coverage:
  checked: '2026-12-14'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.caution.co/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Caution is a verifiable compute platform that enables teams to deploy sensitive applications into secure enclaves, providing independent verification that running software matches reviewed source code and build inputs. It supports reproducible builds, encryption, and AI‑assisted deployment tooling, helping organizations protect data during computation and meet compliance requirements. The platform offers documentation, quickstart guides, and customer stories to accelerate adoption.
image: https://caution.co/assets/imgs/opengraph/og-home.png
json_schemas:
- name: GetResponse
  property_count: 1
  slug: caution-get-response
- name: PostAttestationRequest
  property_count: 1
  slug: caution-post-attestation-request
- name: PostAttestationResponse
  property_count: 1
  slug: caution-post-attestation-response
jsonld:
- class_count: 3
  name: Caution Context
  property_count: 2
  slug: caution-context
layout: provider
modified: '2026-12-13'
name: Caution
nav: Providers
network: true
overview: 'Caution is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compute, Security, Verifiable, and Enclaves.


  The Caution catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Caution''s developer surface includes CLI, getting-started guide, changelog, API reference, documentation, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Caution Plans Pricing
  plan_count: 5
  slug: caution-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Caution API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: caution-rules
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 37.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.44
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.9
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 40.4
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
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Caution Domain Security
  slug: caution-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Caution Vulnerability Disclosure
  slug: caution-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: caution
tags:
- Company
- Compute
- Security
- Verifiable
- Enclaves
website: https://caution.co
---
