---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 1
  name: Lambda Com Agentic Access
  operation_count: 77
  slug: lambda-com-agentic-access
  summary_line: 77 operations · 38 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The Lambda Cloud API provides a set of REST API endpoints to create and manage Lambda Cloud resources.
  name: Lambda Cloud API
  slug: lambda-cloud-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The account the requester belongs to.
  name: Lambda Com Account API
  slug: lambda-com-account-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: API keys by ID, independent of the identity that owns them.
  name: Lambda Com API keys API
  slug: lambda-com-api-keys-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The Audit Events API from Lambda Com, for audit events.
  name: Lambda Com Audit Events API
  slug: lambda-com-audit-events-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The Filesystems API from Lambda Com, for filesystems.
  name: Lambda Com Filesystems API
  slug: lambda-com-filesystems-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The Firewalls API from Lambda Com, for firewalls.
  name: Lambda Com Firewalls API
  slug: lambda-com-firewalls-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: Groups of identities, their memberships, and the roles and workspaces assigned to them.
  name: Lambda Com Groups API
  slug: lambda-com-groups-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: 'Users and service identities in an account, and what each one holds: API keys, group memberships, role assignments, and workspaces.'
  name: Lambda Com Identities API
  slug: lambda-com-identities-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The Images API from Lambda Com, for images.
  name: Lambda Com Images API
  slug: lambda-com-images-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The Instances API from Lambda Com, for instances.
  name: Lambda Com Instances API
  slug: lambda-com-instances-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The Regions API from Lambda Com, for regions.
  name: Lambda Com Regions API
  slug: lambda-com-regions-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: Predefined and custom roles, and where each is assigned.
  name: Lambda Com Roles API
  slug: lambda-com-roles-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The SSH keys API from Lambda Com, for ssh keys.
  name: Lambda Com SSH keys API
  slug: lambda-com-ssh-keys-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The Lambda Support Ticketing API is currently in beta. Contact support to enable access.
  name: Lambda Com Support Tickets API
  slug: lambda-com-support-tickets-api
- baseURL: https://cloud.lambda.com/
  baseurl_source: declared
  description: The Workspaces API from Lambda Com, for workspaces.
  name: Lambda Com Workspaces API
  slug: lambda-com-workspaces-api
artifact_total: 26
common:
- group: agent
  href: https://artifacts.apis.io/lambda-com/agentic-access/lambda-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lambda-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lambda-com/plans/lambda-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lambda-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lambda-com/rules/lambda-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lambda-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lambda-com/json-ld/lambda-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lambda-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lambda-com/vocabulary/lambda-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lambda-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lambda-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lambda-com/data-model/lambda-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lambda-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lambda.com/
- group: auth
  href: https://artifacts.apis.io/lambda-com/security/lambda-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lambda-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/lambda-com/errors/lambda-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lambda-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lambda-com/conformance/lambda-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lambda-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lambda-com/llms/lambda-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lambda-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lambda-com/well-known/lambda-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lambda-com-security.txt
- group: agent
  href: https://artifacts.apis.io/lambda-com/well-known/lambda-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lambda-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lambda-com/hosts/lambda-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lambda-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lambda-com/vendors/lambda-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lambda-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lambda.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://lambda.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lambda.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lambda.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://lambda.com/pricing
- group: start
  title: ''
  type: Login
  url: https://lambda.com/login
- group: other
  title: ''
  type: Leadership
  url: https://lambda.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://lambda.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lambda.com/hardware/servers/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lambda.com/
- group: auth
  href: https://artifacts.apis.io/lambda-com/authentication/lambda-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lambda-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lambda-com/security/lambda-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lambda-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lambda-com/security/lambda-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lambda-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lambda-com/security/lambda-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lambda-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lambda.com
created: '2026-12-14'
description: Lambda provides an AI compute platform delivering large‑scale GPU infrastructure for deep learning, model training, and global AI deployment. Their cloud services enable developers to launch on‑demand instances or reserve clusters across a range of NVIDIA GPUs, supporting high‑performance workloads for research and production AI applications.
image: https://lambda.com/hubfs/OPENGRAPH%20-%20Main-1.png
jsonld:
- class_count: 104
  name: Lambda Com Context
  property_count: 139
  slug: lambda-com-context
layout: provider
modified: '2026-12-14'
name: Lambda Com
nav: Providers
network: true
overview: 'Lambda Com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Account API, API keys API, Audit Events API, and 12 more. Tagged areas include AI Compute, Cloud Infrastructure, Supercomputers, GPU Instances, and Enterprise AI.


  The Lambda Com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lambda Com''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, authentication, and 25 more developer resources.'
plans:
- name: Lambda Com Plans Pricing
  plan_count: 21
  slug: lambda-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Lambda Com API Rules
  rule_count: 61
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 5
  slug: lambda-com-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.36
      facet: regulatory
      mean: 15.1
      score: 37.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.04
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 41.3
    discoverability: 85.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Lambda Com Authentication
  slug: lambda-com-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Lambda Com Domain Security
  slug: lambda-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lambda Com Vulnerability Disclosure
  slug: lambda-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Lambda Com Trust Center
  slug: lambda-com-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017
skill_count: 3
skills:
- name: lambda-com-create-identity-with-role
  slug: lambda-com-create-identity-with-role
  url: https://artifacts.apis.io/lambda-com/skills/lambda-com-create-identity-with-role.md
- name: lambda-com-create-workspace
  slug: lambda-com-create-workspace
  url: https://artifacts.apis.io/lambda-com/skills/lambda-com-create-workspace.md
- name: lambda-com-launch-instance
  slug: lambda-com-launch-instance
  url: https://artifacts.apis.io/lambda-com/skills/lambda-com-launch-instance.md
slug: lambda-com
tags:
- AI Compute
- Cloud Infrastructure
- Supercomputers
- GPU Instances
- Enterprise AI
website: https://lambda.com
---
