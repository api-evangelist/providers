---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 2
  name: Algorithmia Agentic Access
  operation_count: 127
  slug: algorithmia-com-agentic-access
  summary_line: 127 operations · 70 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Platform administration operations
  name: Algorithmia Admin API
  slug: algorithmia-com-admin-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Algorithm operations
  name: Algorithmia Algorithms API
  slug: algorithmia-com-algorithms-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Authentication and API key management
  name: Algorithmia Auth API
  slug: algorithmia-com-auth-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Algorithm build operations
  name: Algorithmia Builds API
  slug: algorithmia-com-builds-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: The connections API from Algorithmia, for connections.
  name: Algorithmia Connections API
  slug: algorithmia-com-connections-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Data connector operations
  name: Algorithmia Connectors API
  slug: algorithmia-com-connectors-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Data API operations
  name: Algorithmia Data API
  slug: algorithmia-com-data-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Event listener operations
  name: Algorithmia Eventlisteners API
  slug: algorithmia-com-eventlisteners-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Platform front-end configuration
  name: Algorithmia Frontend API
  slug: algorithmia-com-frontend-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Platform invite code management
  name: Algorithmia Invites API
  slug: algorithmia-com-invites-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: The notifications API from Algorithmia, for notifications.
  name: Algorithmia Notifications API
  slug: algorithmia-com-notifications-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Organization operations
  name: Algorithmia Organizations API
  slug: algorithmia-com-organizations-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Optional registries images for mirroring
  name: Algorithmia Registries API
  slug: algorithmia-com-registries-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: The reservations API from Algorithmia, for reservations.
  name: Algorithmia Reservations API
  slug: algorithmia-com-reservations-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Source code management operations
  name: Algorithmia Scm API
  slug: algorithmia-com-scm-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Secret store operations
  name: Algorithmia Secrets API
  slug: algorithmia-com-secrets-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Platform front-end style configuration
  name: Algorithmia Style API
  slug: algorithmia-com-style-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: Platform usage information
  name: Algorithmia Usage API
  slug: algorithmia-com-usage-api
- baseURL: https://api.algorithmia.com
  baseurl_source: declared
  description: User operations
  name: Algorithmia Users API
  slug: algorithmia-com-users-api
artifact_total: 29
common:
- group: agent
  href: https://artifacts.apis.io/algorithmia-com/agentic-access/algorithmia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/algorithmia-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/algorithmia-com/rate-limits/algorithmia-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/algorithmia-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/algorithmia-com/rules/algorithmia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/algorithmia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/algorithmia-com/json-ld/algorithmia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/algorithmia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/algorithmia-com/vocabulary/algorithmia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/algorithmia-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/algorithmia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/algorithmia-com/data-model/algorithmia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algorithmia-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/algorithmia-com/cli/algorithmia-com-cli.yml
  title: ''
  type: CLI
  url: cli/algorithmia-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/algorithmia-com/changelog/algorithmia-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/algorithmia-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/algorithmia-com/conventions/algorithmia-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/algorithmia-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/algorithmia-com/lifecycle/algorithmia-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/algorithmia-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/algorithmia-com/errors/algorithmia-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/algorithmia-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/algorithmia-com/errors/algorithmia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algorithmia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algorithmia-com/conformance/algorithmia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algorithmia-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/algorithmia-com/overlays/algorithmia-com-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/algorithmia-com-management-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/algorithmia-com/llms/algorithmia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algorithmia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/algorithmia-com/hosts/algorithmia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algorithmia-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/algorithmia-com/integrations/algorithmia-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/algorithmia-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/algorithmia-com/vendors/algorithmia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algorithmia-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/algorithmia-com/packages/algorithmia-com-packages.yml
  title: ''
  type: SDKs
  url: packages/algorithmia-com-packages.yml
- group: build
  href: https://artifacts.apis.io/algorithmia-com/packages/algorithmia-com-packages.yml
  title: ''
  type: Packages
  url: packages/algorithmia-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.datarobot.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datarobot.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.datarobot.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.datarobot.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.datarobot.com/en/docs/agentic-ai/agentic-develop/agentic-get-started.html#restricted-network-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.datarobot.com/
- group: auth
  href: https://artifacts.apis.io/algorithmia-com/authentication/algorithmia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algorithmia-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/algorithmia-com/security/algorithmia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algorithmia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algorithmia.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/algorithmiaio
created: '2026-12-09'
description: Algorithmia was a Seattle-based machine learning operations (MLOps) company whose platform deployed, served and managed ML models as autoscaling serverless microservices callable through a REST API, with client SDKs published in its GitHub organization (algorithmiaio). DataRobot announced its acquisition of Algorithmia on July 27, 2021, and algorithmia.com now redirects to the DataRobot AI Platform product page; the platform continues as part of DataRobot, which is profiled separately. Algorithmia was backed by Gradient Ventures.
image: https://avatars.githubusercontent.com/u/5078755?s=280&v=4
jsonld:
- class_count: 106
  name: Algorithmia Com Context
  property_count: 214
  slug: algorithmia-com-context
layout: provider
modified: '2026-12-09'
name: Algorithmia
nav: Providers
network: true
overview: 'Algorithmia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Admin API, Algorithms API, Auth API, and 16 more. Tagged areas include Company, Machine Learning, MLOps, Model Deployment, and Serverless.


  The Algorithmia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Algorithmia''s developer surface includes CLI, changelog, support, engineering blog, getting-started guide, documentation, authentication, and 24 more developer resources.'
plans:
- name: Algorithmia Plans Pricing
  plan_count: 0
  slug: algorithmia-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Algorithmia Rate Limits
  slug: algorithmia-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Algorithmia API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 11
  slug: algorithmia-com-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 15.1
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.02
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 63.7
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Algorithmia Authentication
  slug: algorithmia-com-authentication
  summary_line: apiKey · 7 schemes
- kind: domain-security
  name: Algorithmia Domain Security
  slug: algorithmia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: algorithmia-build-and-publish-an-algorithm
  slug: algorithmia-com-build-and-publish-an-algorithm
  url: https://artifacts.apis.io/algorithmia-com/skills/algorithmia-com-build-and-publish-an-algorithm.md
- name: algorithmia-call-an-algorithm
  slug: algorithmia-com-call-an-algorithm
  url: https://artifacts.apis.io/algorithmia-com/skills/algorithmia-com-call-an-algorithm.md
- name: algorithmia-manage-organization-members
  slug: algorithmia-com-manage-organization-members
  url: https://artifacts.apis.io/algorithmia-com/skills/algorithmia-com-manage-organization-members.md
slug: algorithmia-com
tags:
- Company
- Machine Learning
- MLOps
- Model Deployment
- Serverless
- Artificial Intelligence
- Acquired
website: https://algorithmia.com/
---
