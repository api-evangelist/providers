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
    auth_clarity: served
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/paladincyber/rules/paladincyber-rules.yml
  title: ''
  type: Spectral
  url: rules/paladincyber-rules.yml
- group: design
  href: https://artifacts.apis.io/paladincyber/json-ld/paladincyber-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paladincyber-context.jsonld
- group: design
  href: https://artifacts.apis.io/paladincyber/vocabulary/paladincyber-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paladincyber-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paladincyber/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paladincyber/data-model/paladincyber-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paladincyber-data-model.yml
- group: design
  href: https://artifacts.apis.io/paladincyber/errors/paladincyber-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paladincyber-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paladincyber/conformance/paladincyber-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paladincyber-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paladincyber/well-known/paladincyber-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paladincyber-well-known.yml
- group: other
  href: https://artifacts.apis.io/paladincyber/hosts/paladincyber-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paladincyber-hosts.yml
- group: other
  href: https://artifacts.apis.io/paladincyber/vendors/paladincyber-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paladincyber-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.upfort.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.upfort.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.upfort.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.upfort.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.upfort.com/
- group: auth
  href: https://artifacts.apis.io/paladincyber/security/paladincyber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paladincyber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.upfort.com
coverage:
  checked: '2026-12-18'
  detail: Paladincyber has no identifiable API surface; the only discovered spec is for Upfort, a different company.
  evidence:
  - status: 200
    url: https://api-docs.upfort.com/openapi.yaml
  reason: not-a-software-company
  state: none
created: '2026-12-18'
description: Upfort, operating under the brand Paladincyber, provides cyber protection solutions for businesses and homes. Their platform offers email protection, web protection, phishing simulations, risk monitoring, security training, and extended protection services. Upfort aims to accelerate global cyber resilience by making comprehensive security accessible to all organizations, addressing the growing threat of cyber attacks and the insurance gap.
image: https://cdn.prod.website-files.com/64dba0e62c92201d77a244b2/653da6fb84a3efc081159206_Upfort%20thumbnail.png
jsonld:
- class_count: 6
  name: Paladincyber Context
  property_count: 30
  slug: paladincyber-context
layout: provider
modified: '2026-12-18'
name: Paladincyber
nav: Providers
network: true
overview: 'Paladincyber publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Protection, Email, Web, and Phishing.


  The Paladincyber catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Paladincyber''s developer surface includes support, engineering blog, API reference, and 14 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Paladincyber API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: paladincyber-rules
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.7
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 15.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Paladincyber Domain Security
  slug: paladincyber-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: paladincyber-subscription-lifecycle
  slug: paladincyber-subscription-lifecycle
  url: https://artifacts.apis.io/paladincyber/skills/paladincyber-subscription-lifecycle.md
slug: paladincyber
tags:
- Cybersecurity
- Protection
- Email
- Web
- Phishing
- Risk Monitoring
website: https://www.upfort.com
---
