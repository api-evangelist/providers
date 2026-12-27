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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public website resources API documented at https://getrenterra.com/docs
  name: Renterra Public Resources
  slug: renterra-public-resources
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/renterra/plans/renterra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/renterra-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/renterra/rules/renterra-rules.yml
  title: ''
  type: Spectral
  url: rules/renterra-rules.yml
- group: design
  href: https://artifacts.apis.io/renterra/json-ld/renterra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/renterra-context.jsonld
- group: design
  href: https://artifacts.apis.io/renterra/vocabulary/renterra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/renterra-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/renterra/data-model/renterra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/renterra-data-model.yml
- group: design
  href: https://artifacts.apis.io/renterra/errors/renterra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/renterra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/renterra/conformance/renterra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/renterra-conformance.yml
- group: agent
  href: https://artifacts.apis.io/renterra/llms/renterra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renterra-llms.txt
- group: auth
  href: https://artifacts.apis.io/renterra/well-known/renterra-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/renterra-help-security.txt
- group: agent
  href: https://artifacts.apis.io/renterra/well-known/renterra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/renterra-well-known.yml
- group: other
  href: https://artifacts.apis.io/renterra/hosts/renterra-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/renterra-hosts.yml
- group: other
  href: https://artifacts.apis.io/renterra/vendors/renterra-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/renterra-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.getrenterra.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://getrenterra.com/learn-more/customer-onboarding-and-support
- group: auth
  href: https://artifacts.apis.io/renterra/security/renterra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/renterra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/renterra/security/renterra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renterra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrenterra.com
- group: docs
  title: ''
  type: Documentation
  url: https://getrenterra.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://getrenterra.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrenterra.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrenterra.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://getrenterra.com/blog
created: '2026-12-20'
description: Renterra provides cloud‑based equipment rental software for independent yards and heavy‑equipment rental companies in the US and Canada. The platform enables quoting, booking, dispatch, inspection, service, invoicing and communication across web, iOS and Android, helping businesses manage inventory, maintenance work orders and customer relationships in a single SaaS solution.
image: https://imagedelivery.net/9zoJXM5exLIp-vatPpB_Pg/e7376948-ae47-4993-f2da-7f70815ca400/renterra1200
jsonld:
- class_count: 1
  name: Renterra Context
  property_count: 8
  slug: renterra-context
layout: provider
modified: '2026-12-20'
name: Renterra
nav: Providers
network: true
overview: 'Renterra publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Equipment Rental, Software-as-a-Service, Heavy Equipment, and US-Canada.


  The Renterra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Renterra''s developer surface includes support, getting-started guide, documentation, pricing, engineering blog, and 17 more developer resources.'
plans:
- name: Renterra Plans Pricing
  plan_count: 3
  slug: renterra-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Renterra API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: renterra-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 30.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Renterra Domain Security
  slug: renterra-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Renterra Trust Center
  slug: renterra-trust-center
  summary_line: trust center published
slug: renterra
tags:
- Company
- Equipment Rental
- Software-as-a-Service
- Heavy Equipment
- US-Canada
website: https://getrenterra.com
---
