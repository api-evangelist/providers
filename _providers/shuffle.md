---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Shuffle Agentic Access
  operation_count: 47
  slug: shuffle-agentic-access
  summary_line: 47 operations · 23 acting
api_count: 1
apis:
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Administration API from Shuffle — 1 operation(s) for administration.
  name: Shuffle Administration API
  slug: shuffle-administration-api
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Apps API from Shuffle — 8 operation(s) for apps.
  name: Shuffle Apps API
  slug: shuffle-apps-api
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Datastore API from Shuffle — 4 operation(s) for datastore.
  name: Shuffle Datastore API
  slug: shuffle-datastore-api
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Files API from Shuffle — 5 operation(s) for files.
  name: Shuffle Files API
  slug: shuffle-files-api
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Notifications API from Shuffle — 3 operation(s) for notifications.
  name: Shuffle Notifications API
  slug: shuffle-notifications-api
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Organizations API from Shuffle — 3 operation(s) for organizations.
  name: Shuffle Organizations API
  slug: shuffle-organizations-api
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Triggers API from Shuffle — 2 operation(s) for triggers.
  name: Shuffle Triggers API
  slug: shuffle-triggers-api
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Users API from Shuffle — 5 operation(s) for users.
  name: Shuffle Users API
  slug: shuffle-users-api
- baseURL: https://shuffler.io/api/v1
  baseurl_source: declared
  description: The Workflows API from Shuffle — 9 operation(s) for workflows.
  name: Shuffle Workflows API
  slug: shuffle-workflows-api
artifact_total: 34
collections:
- collection_type: open
  name: Shuffle Administration API
  slug: open-shuffle-administration-api
- collection_type: open
  name: Shuffle Administration Apps API
  slug: open-shuffle-apps-api
- collection_type: open
  name: Shuffle Administration Datastore API
  slug: open-shuffle-datastore-api
- collection_type: open
  name: Shuffle Administration Files API
  slug: open-shuffle-files-api
- collection_type: open
  name: Shuffle Administration Notifications API
  slug: open-shuffle-notifications-api
- collection_type: open
  name: Shuffle Administration Organizations API
  slug: open-shuffle-organizations-api
- collection_type: open
  name: Shuffle Administration Triggers API
  slug: open-shuffle-triggers-api
- collection_type: open
  name: Shuffle Administration Users API
  slug: open-shuffle-users-api
- collection_type: open
  name: Shuffle Administration Workflows API
  slug: open-shuffle-workflows-api
- collection_type: open
  name: Shuffle API
  slug: open-shuffle
common:
- group: commercial
  href: https://artifacts.apis.io/shuffle/plans/shuffle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shuffle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shuffle/rate-limits/shuffle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shuffle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shuffle/finops/shuffle-finops.yml
  title: ''
  type: FinOps
  url: finops/shuffle-finops.yml
- group: company
  title: ''
  type: Website
  url: https://shuffler.io
- group: agent
  href: https://artifacts.apis.io/shuffle/agentic-access/shuffle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shuffle-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shuffle/security/shuffle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shuffle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shuffle/security/shuffle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shuffle-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shuffle/authentication/shuffle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shuffle-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shuffleeditor
- group: agent
  title: ''
  type: LlmsText
  url: https://shuffler.io/llms.txt
created: '2026-05-02'
description: Shuffle is an open source security automation platform (SOAR) built for and by security professionals. The platform enables security teams to orchestrate workflows across their entire security tool stack using a no-code/low-code interface powered by OpenAPI integrations. Shuffle provides workflow automation, app integration, webhook triggers, scheduled executions, file storage, and organization management via a comprehensive REST API. It follows the Unix philosophy of doing one thing well — connecting security tools through REST APIs.
examples:
- key_count: 4
  name: Shuffle Create Workflow Example
  slug: shuffle-create-workflow-example
- key_count: 4
  name: Shuffle Execute Workflow Example
  slug: shuffle-execute-workflow-example
finops:
- has_sources: false
  method: generated
  name: Shuffle Finops
  primary_unit: request
  service_category: API
  slug: shuffle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shuffle.png
json_schemas:
- name: Shuffle Workflow Execution
  property_count: 9
  slug: shuffle-execution
- name: Shuffle Workflow
  property_count: 12
  slug: shuffle-workflow
json_structures:
- name: Shuffle Workflow Structure
  property_count: 0
  slug: shuffle-workflow-structure
jsonld:
- class_count: 13
  name: Shuffle Context
  property_count: 18
  slug: shuffle-context
layout: provider
modified: '2026-09-16'
name: Shuffle
nav: Providers
network: true
overview: 'Shuffle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Administration API, Apps API, Datastore API, and 6 more. Tagged areas include Security, Workflows, Automation, SOAR, and Orchestration.


  The Shuffle catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Shuffle''s developer surface includes authentication and 9 more developer resources.'
plans:
- name: Shuffle Plans Pricing
  plan_count: 3
  slug: shuffle-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Shuffle Rate Limits
  slug: shuffle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Shuffle — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: shuffle-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Shuffle API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: shuffle-rules
score:
  band: developing
  composite: 44.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.37
  coverage:
    artifact_dirs: 23
    catalog_earned: 72.0
    catalog_earned_first_party: 0.0
    catalog_gap: 43.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 71.6
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 44.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shuffle/shuffle-2026-06-20T193850.png
security:
- kind: authentication
  name: Shuffle Authentication
  slug: shuffle-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shuffle Domain Security
  slug: shuffle-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Shuffle Vulnerability Disclosure
  slug: shuffle-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: shuffle
tags:
- Security
- Workflows
- Automation
- SOAR
- Orchestration
- Open Source
website: https://shuffler.io
---
