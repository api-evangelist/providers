---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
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
  score: 18.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.frazzlecrm.com
  baseurl_source: declared
  description: 'FrazzleCRM API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-09); not the provider''s own document.'
  name: FrazzleCRM API
  slug: frazzlecrm-com-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/frazzlecrm-com/plans/frazzlecrm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frazzlecrm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/frazzlecrm-com/rules/frazzlecrm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/frazzlecrm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/frazzlecrm-com/json-ld/frazzlecrm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frazzlecrm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/frazzlecrm-com/vocabulary/frazzlecrm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frazzlecrm-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/frazzlecrm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/frazzlecrm-com/data-model/frazzlecrm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frazzlecrm-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/frazzlecrm-com/changelog/frazzlecrm-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/frazzlecrm-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/frazzlecrm-com/authentication/frazzlecrm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/frazzlecrm-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/frazzlecrm-com/conformance/frazzlecrm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frazzlecrm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frazzlecrm-com/llms/frazzlecrm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frazzlecrm-com-llms.txt
- group: other
  href: https://artifacts.apis.io/frazzlecrm-com/hosts/frazzlecrm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frazzlecrm-com-hosts.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.frazzlecrm.com/integrations/webhooks
- group: start
  title: ''
  type: SignUp
  url: https://app.frazzlecrm.com/signup
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.frazzlecrm.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.frazzlecrm.com/ai
- group: auth
  href: https://artifacts.apis.io/frazzlecrm-com/security/frazzlecrm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frazzlecrm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frazzlecrm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.frazzlecrm.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.frazzlecrm.com/docs
- group: operate
  title: ''
  type: Support
  url: https://www.frazzlecrm.com/
- group: company
  title: ''
  type: Blog
  url: https://www.frazzlecrm.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.frazzlecrm.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frazzlecrm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frazzlecrm.com/privacy
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's documented hosts.
  evidence:
  - status: 404
    url: https://app.frazzlecrm.com/openapi.json
  - status: 404
    url: https://app.frazzlecrm.com/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FrazzleCRM provides a visual funnel mapping CRM platform that combines automation and AI. Users can design flow maps that directly execute as automations, manage contacts, send emails, SMS, and integrate with AI tools like Claude and ChatGPT. The service offers a free tier with limited flows and contacts, and paid plans for advanced features. It emphasizes transparency with public metrics and a community‑focused approach, targeting agencies, coaches, e‑commerce, SaaS, and other businesses.
image: https://www.frazzlecrm.com/og-share.png
json_schemas:
- name: PostApiV1AppointmentsRequest
  property_count: 4
  slug: frazzlecrm-com-post-api-v1-appointments-request
- name: PostApiV1AutomationsIdTriggerRequest
  property_count: 2
  slug: frazzlecrm-com-post-api-v1-automations-id-trigger-request
- name: PostApiV1ContactsRequest
  property_count: 5
  slug: frazzlecrm-com-post-api-v1-contacts-request
- name: PutApiV1ContactsIdRequest
  property_count: 2
  slug: frazzlecrm-com-put-api-v1-contacts-id-request
jsonld:
- class_count: 4
  name: Frazzlecrm Com Context
  property_count: 9
  slug: frazzlecrm-com-context
layout: provider
modified: '2026-11-08'
name: FrazzleCRM
nav: Providers
network: true
overview: 'FrazzleCRM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Automation, Artificial Intelligence, and Software-as-a-Service.


  The FrazzleCRM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FrazzleCRM''s developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, API reference, support, and 17 more developer resources.'
plans:
- name: FrazzleCRM Plans Pricing
  plan_count: 5
  slug: frazzlecrm-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: FrazzleCRM API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: frazzlecrm-com-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 40.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.64
  coverage:
    artifact_dirs: 22
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.6
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 40.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frazzlecrm-com/frazzlecrm-com-2026-12-08T210723.png
security:
- kind: authentication
  name: FrazzleCRM Authentication
  slug: frazzlecrm-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FrazzleCRM Domain Security
  slug: frazzlecrm-com-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 1
skills:
- name: frazzlecrm-com-create-contact-and-trigger-automation
  slug: frazzlecrm-com-create-contact-and-trigger-automation
  url: https://artifacts.apis.io/frazzlecrm-com/skills/frazzlecrm-com-create-contact-and-trigger-automation.md
slug: frazzlecrm-com
tags:
- Company
- CRM
- Automation
- Artificial Intelligence
- Software-as-a-Service
website: https://www.frazzlecrm.com/
---
