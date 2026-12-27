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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 56
  human_in_the_loop: 4
  name: Pushary Agentic Access
  operation_count: 94
  slug: pushary-com-agentic-access
  summary_line: 94 operations · 56 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Who this key is, and what it can reach.
  name: Pushary Account API
  slug: pushary-com-account-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Machines agents run on.
  name: Pushary Agents API
  slug: pushary-com-agents-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Evaluate an action against the workspace policy.
  name: Pushary Authorization API
  slug: pushary-com-authorization-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Scheduled and on-demand notification campaigns.
  name: Pushary Campaigns API
  slug: pushary-com-campaigns-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Ask a human, and read what they decided.
  name: Pushary Decisions API
  slug: pushary-com-decisions-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Connect one of your end-users to phone approvals.
  name: Pushary Enrollment API
  slug: pushary-com-enrollment-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Event-triggered notification automations.
  name: Pushary Flows API
  slug: pushary-com-flows-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Per-end-user API keys for multi-tenant agent runtimes.
  name: Pushary Keys API
  slug: pushary-com-keys-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Send a push notification.
  name: Pushary Notifications API
  slug: pushary-com-notifications-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: The people a site can notify.
  name: Pushary Subscribers API
  slug: pushary-com-subscribers-api
- baseURL: https://pushary.com
  baseurl_source: declared
  description: Reusable notification content.
  name: Pushary Templates API
  slug: pushary-com-templates-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/pushary-com/capabilities/pushary-com-capability-edges.yml
  title: Pushary Business Capability Map
  type: CapabilityMap
  url: capabilities/pushary-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pushary-com/agentic-access/pushary-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pushary-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pushary-com/plans/pushary-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pushary-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pushary-com/rules/pushary-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pushary-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pushary-com/json-ld/pushary-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pushary-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pushary-com/vocabulary/pushary-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pushary-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pushary-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pushary-com/data-model/pushary-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pushary-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/pushary-com/cli/pushary-com-cli.yml
  title: ''
  type: CLI
  url: cli/pushary-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/pushary-com/changelog/pushary-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pushary-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/pushary-com/conventions/pushary-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pushary-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pushary-com/conventions/pushary-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pushary-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pushary-com/errors/pushary-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pushary-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pushary-com/conformance/pushary-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pushary-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pushary-com/llms/pushary-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pushary-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pushary-com/well-known/pushary-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pushary-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pushary-com/hosts/pushary-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pushary-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pushary-com/vendors/pushary-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pushary-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pushary.com/terms
- group: operate
  title: ''
  type: Support
  url: https://pushary.com/support
- group: auth
  title: ''
  type: Security
  url: https://pushary.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pushary.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://pushary.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pushary
- group: operate
  title: ''
  type: ChangeLog
  url: https://pushary.com/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://pushary.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://pushary.com/docs/agents/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://pushary.com/docs/agents/reference/cli
- group: auth
  href: https://artifacts.apis.io/pushary-com/authentication/pushary-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pushary-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pushary-com/security/pushary-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pushary-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pushary-com/security/pushary-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pushary-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pushary-com/security/pushary-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pushary-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pushary.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pushary.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://pushary.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://pushary.com/sign-up?from=agent&plan=agent
created: '2026-11-22'
description: Pushary provides a control panel for AI agents, allowing developers to approve or deny actions from their phone or desktop. It integrates with popular agents like Claude Code, Codex, Cursor, Hermes, and Windsurf, offering fine‑grained permission hooks, auto‑approve rules, and encrypted session transcripts. Plans start at $9.99/month with a free trial, supporting notifications and team collaboration. The service emphasizes security, audit trails, and compliance, targeting developers seeking safe AI automation.
image: https://pushary.com/og-ai-coding.webp?v=2
json_schemas:
- name: Campaign
  property_count: 15
  slug: pushary-com-campaign
- name: CreateDecision
  property_count: 23
  slug: pushary-com-create-decision
- name: DecisionResult
  property_count: 16
  slug: pushary-com-decision-result
- name: SendNotification
  property_count: 11
  slug: pushary-com-send-notification
- name: ServerIdentity
  property_count: 17
  slug: pushary-com-server-identity
- name: Subscriber
  property_count: 15
  slug: pushary-com-subscriber
jsonld:
- class_count: 48
  name: Pushary Com Context
  property_count: 139
  slug: pushary-com-context
layout: provider
modified: '2026-11-22'
name: Pushary
nav: Providers
network: true
overview: 'Pushary publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Agents API, Authorization API, and 8 more. Tagged areas include Artificial Intelligence, Automation, Developer Tools, Security, and Software-as-a-Service.


  The Pushary catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pushary''s developer surface includes CLI, changelog, support, engineering blog, getting-started guide, API reference, authentication, and 29 more developer resources.'
plans:
- name: Pushary Plans Pricing
  plan_count: 7
  slug: pushary-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Pushary API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 6
  slug: pushary-com-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.22
  coverage:
    artifact_dirs: 28
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 77.8
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pushary Authentication
  slug: pushary-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pushary Domain Security
  slug: pushary-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pushary Vulnerability Disclosure
  slug: pushary-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Pushary Trust Center
  slug: pushary-com-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: pushary-com-create-and-send-campaign
  slug: pushary-com-create-and-send-campaign
  url: https://artifacts.apis.io/pushary-com/skills/pushary-com-create-and-send-campaign.md
- name: pushary-com-decision-workflow
  slug: pushary-com-decision-workflow
  url: https://artifacts.apis.io/pushary-com/skills/pushary-com-decision-workflow.md
- name: pushary-com-send-and-read-notification
  slug: pushary-com-send-and-read-notification
  url: https://artifacts.apis.io/pushary-com/skills/pushary-com-send-and-read-notification.md
- name: pushary-com-template-crud
  slug: pushary-com-template-crud
  url: https://artifacts.apis.io/pushary-com/skills/pushary-com-template-crud.md
slug: pushary-com
tags:
- Artificial Intelligence
- Automation
- Developer Tools
- Security
- Software-as-a-Service
website: https://pushary.com/
---
