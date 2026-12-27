---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides free JSON and CSV files of UK AI subscription prices, agent availability and adoption statistics.
  name: UK AI Data Feed
  slug: uk-ai-data-feed
- description: UK AI Facts Feed (AI Agents UK) API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: UK AI Facts Feed (AI Agents UK) API
  slug: aiagents-org-uk-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/aiagents-org-uk/plans/aiagents-org-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiagents-org-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiagents-org-uk/rules/aiagents-org-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/aiagents-org-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/aiagents-org-uk/json-ld/aiagents-org-uk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aiagents-org-uk-context.jsonld
- group: design
  href: https://artifacts.apis.io/aiagents-org-uk/vocabulary/aiagents-org-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aiagents-org-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aiagents-org-uk/data-model/aiagents-org-uk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aiagents-org-uk-data-model.yml
- group: design
  href: https://artifacts.apis.io/aiagents-org-uk/conformance/aiagents-org-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiagents-org-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiagents-org-uk/llms/aiagents-org-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiagents-org-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/aiagents-org-uk/well-known/aiagents-org-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiagents-org-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiagents-org-uk/hosts/aiagents-org-uk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiagents-org-uk-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiagents.org.uk/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/aiagents-org-uk/security/aiagents-org-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiagents-org-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiagents.org.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://aiagents.org.uk/open-data/
coverage:
  checked: '2026-12-20'
  detail: The provider only offers static data files (JSON/CSV) without a programmable API.
  evidence:
  - status: 200
    url: https://aiagents.org.uk/open-data/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: AI Agents UK provides a free, regularly updated JSON and CSV feed of UK AI subscription prices, agent availability, and adoption statistics, each with source citations and checked dates. The site offers plain‑English guides, VAT information, and regulatory guidance for UK businesses and consumers, all without requiring sign‑up or API keys.
image: https://aiagents.org.uk/wp-content/uploads/2026/10/aiagents-og-home.png
json_schemas:
- name: GetCliInstallCmdResponse
  property_count: 1
  slug: aiagents-org-uk-get-cli-install-cmd-response
jsonld:
- class_count: 1
  name: Aiagents Org Uk Context
  property_count: 1
  slug: aiagents-org-uk-context
layout: provider
modified: '2026-12-20'
name: UK AI Facts Feed (AI Agents UK)
nav: Providers
network: true
overview: 'UK AI Facts Feed (AI Agents UK) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, United Kingdom, Data, and Pricing.


  The UK AI Facts Feed (AI Agents UK) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UK AI Facts Feed (AI Agents UK)''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: UK AI Facts Feed (AI Agents UK) Plans Pricing
  plan_count: 33
  slug: aiagents-org-uk-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: UK AI Facts Feed (AI Agents UK) API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: aiagents-org-uk-rules
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 15.1
      score: 16.0
      weight: 0.15
    base: 22.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UK AI Facts Feed (AI Agents UK) Domain Security
  slug: aiagents-org-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiagents-org-uk
tags:
- Company
- Artificial Intelligence
- United Kingdom
- Data
- Pricing
- Subscription
website: https://aiagents.org.uk/
---
