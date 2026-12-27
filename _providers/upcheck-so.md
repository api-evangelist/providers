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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Everything the Upcheck dashboard can do, over HTTPS.
  name: Upcheck API
  slug: upcheck-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/upcheck-so/rules/upcheck-so-rules.yml
  title: ''
  type: Spectral
  url: rules/upcheck-so-rules.yml
- group: design
  href: https://artifacts.apis.io/upcheck-so/json-ld/upcheck-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upcheck-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/upcheck-so/vocabulary/upcheck-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upcheck-so-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/upcheck-so/conformance/upcheck-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upcheck-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/upcheck-so/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/upcheck-so/data-model/upcheck-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upcheck-so-data-model.yml
- group: design
  href: https://artifacts.apis.io/upcheck-so/errors/upcheck-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upcheck-so-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/upcheck-so/llms/upcheck-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upcheck-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/upcheck-so/well-known/upcheck-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upcheck-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/upcheck-so/hosts/upcheck-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upcheck-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/upcheck-so/vendors/upcheck-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upcheck-so-vendors.yml
- group: auth
  href: https://artifacts.apis.io/upcheck-so/security/upcheck-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upcheck-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upcheck.so/
- group: docs
  title: ''
  type: Documentation
  url: https://upcheck.so/docs
- group: docs
  title: ''
  type: APIReference
  url: https://upcheck.so/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upcheck.so/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upcheck.so/legal/terms
created: '2026-11-27'
description: Upcheck provides website monitoring services for teams, offering uptime checks, SSL/TLS certificate expiry alerts, DNS change detection, domain renewal reminders, and content change monitoring. Users can receive notifications via Email, Slack, Discord, Teams, or Webhooks. The platform includes tools for checking SSL certificates, website availability, DNS lookups, and more, aiming to help teams detect issues before customers notice.
image: https://upcheck.so/og.png?v=1
jsonld:
- class_count: 14
  name: Upcheck So Context
  property_count: 78
  slug: upcheck-so-context
layout: provider
modified: '2026-11-27'
name: Upcheck
nav: Providers
network: true
overview: 'Upcheck publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Monitoring, Websites, Uptime, SSL, and DNS.


  The Upcheck catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Upcheck''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Upcheck API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 3
  slug: upcheck-so-rules
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 22.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 18.0
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Upcheck Domain Security
  slug: upcheck-so-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: upcheck-so-create-and-test-integration
  slug: upcheck-so-create-and-test-integration
  url: https://artifacts.apis.io/upcheck-so/skills/upcheck-so-create-and-test-integration.md
- name: upcheck-so-email-list-create-and-retrieve
  slug: upcheck-so-email-list-create-and-retrieve
  url: https://artifacts.apis.io/upcheck-so/skills/upcheck-so-email-list-create-and-retrieve.md
slug: upcheck-so
tags:
- Monitoring
- Websites
- Uptime
- SSL
- DNS
website: https://upcheck.so/
---
