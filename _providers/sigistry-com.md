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
  band: human-only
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/sigistry-com/rules/sigistry-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sigistry-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sigistry-com/json-ld/sigistry-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sigistry-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sigistry-com/vocabulary/sigistry-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sigistry-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sigistry-com/data-model/sigistry-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sigistry-com-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://sigistry.com/contact
- group: design
  href: https://artifacts.apis.io/sigistry-com/errors/sigistry-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigistry-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sigistry-com/conformance/sigistry-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigistry-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sigistry-com/llms/sigistry-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigistry-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/sigistry-com/well-known/sigistry-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sigistry-com-security.txt
- group: agent
  href: https://artifacts.apis.io/sigistry-com/well-known/sigistry-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sigistry-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sigistry-com/hosts/sigistry-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigistry-com-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://sigistry.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sigistry
- group: company
  title: ''
  type: Blog
  url: https://sigistry.com/blog
- group: auth
  href: https://artifacts.apis.io/sigistry-com/security/sigistry-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sigistry-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sigistry-com/security/sigistry-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigistry-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigistry.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sigistry.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sigistry.com/terms
- group: docs
  title: ''
  type: APIReference
  url: https://sigistry.com/api
created: '2026-11-24'
description: Sigistry operates a verified plugin registry for Claude Code and AI agents, providing a catalog of security‑checked plugins, skills, and MCP tools. The platform ensures each listing is vetted, publishes verification results, and offers free tools such as plugin checkers, SEO checkers, and responsive design validators. It aims to improve safety and reliability of AI‑driven development by continuously re‑verifying plugins and publishing transparency reports.
image: https://sigistry.com/og-image.png
jsonld:
- class_count: 10
  name: Sigistry Com Context
  property_count: 43
  slug: sigistry-com-context
layout: provider
modified: '2026-11-24'
name: Sigistry
nav: Providers
network: true
overview: 'Sigistry publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Plugin Registry, Verification, Claude Code, and OpenAI.


  The Sigistry catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sigistry''s developer surface includes engineering blog, API reference, and 18 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Sigistry API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: sigistry-com-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    base: 20.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.9
  coverage:
    artifact_dirs: 18
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Sigistry Domain Security
  slug: sigistry-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Sigistry Vulnerability Disclosure
  slug: sigistry-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sigistry-com
tags:
- Artificial Intelligence
- Plugin Registry
- Verification
- Claude Code
- OpenAI
website: https://sigistry.com/
---
