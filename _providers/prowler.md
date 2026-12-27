---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 229
  human_in_the_loop: 9
  name: Prowler Agentic Access
  operation_count: 488
  slug: prowler-agentic-access
  summary_line: 488 operations · 229 acting · 9 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for API keys management. These can be used as an alternative to JWT authorization.
  name: Prowler API Keys API
  slug: prowler-api-keys-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for Attack Paths scan status and executing Attack Paths queries.
  name: Prowler Attack Paths API
  slug: prowler-attack-paths-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Billing API from Prowler, for billing.
  name: Prowler Billing API
  slug: prowler-billing-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Alerts / Destinations API from Prowler, for cloud / alerts / destinations.
  name: Prowler Cloud / Alerts / Destinations API
  slug: prowler-cloud-alerts-destinations-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Alerts / Events API from Prowler, for cloud / alerts / events.
  name: Prowler Cloud / Alerts / Events API
  slug: prowler-cloud-alerts-events-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Alerts / Recipients API from Prowler, for cloud / alerts / recipients.
  name: Prowler Cloud / Alerts / Recipients API
  slug: prowler-cloud-alerts-recipients-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Alerts / Rules API from Prowler, for cloud / alerts / rules.
  name: Prowler Cloud / Alerts / Rules API
  slug: prowler-cloud-alerts-rules-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Prowler Cloud specific endpoints for user management.
  name: Prowler Cloud API
  slug: prowler-cloud-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Compliance Overview API from Prowler, for cloud / compliance overview.
  name: Prowler Cloud / Compliance Overview API
  slug: prowler-cloud-compliance-overview-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Compliance Watchlist API from Prowler, for cloud / compliance watchlist.
  name: Prowler Cloud / Compliance Watchlist API
  slug: prowler-cloud-compliance-watchlist-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Ingestion API from Prowler, for cloud / ingestion.
  name: Prowler Cloud / Ingestion API
  slug: prowler-cloud-ingestion-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Lighthouse / Config API from Prowler, for cloud / lighthouse / config.
  name: Prowler Cloud / Lighthouse / Config API
  slug: prowler-cloud-lighthouse-config-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Lighthouse / Event stream API from Prowler, for cloud / lighthouse / event stream.
  name: Prowler Cloud / Lighthouse / Event stream API
  slug: prowler-cloud-lighthouse-event-stream-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Lighthouse / LLM API from Prowler, for cloud / lighthouse / llm.
  name: Prowler Cloud / Lighthouse / LLM API
  slug: prowler-cloud-lighthouse-llm-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Lighthouse / Messages API from Prowler, for cloud / lighthouse / messages.
  name: Prowler Cloud / Lighthouse / Messages API
  slug: prowler-cloud-lighthouse-messages-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Lighthouse / Sessions API from Prowler, for cloud / lighthouse / sessions.
  name: Prowler Cloud / Lighthouse / Sessions API
  slug: prowler-cloud-lighthouse-sessions-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for organization onboarding, discovery, and relationships.
  name: Prowler Cloud / Organization API
  slug: prowler-cloud-organization-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Reports API from Prowler, for cloud / reports.
  name: Prowler Cloud / Reports API
  slug: prowler-cloud-reports-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Cloud / Scan Configuration API from Prowler, for cloud / scan configuration.
  name: Prowler Cloud / Scan Configuration API
  slug: prowler-cloud-scan-configuration-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for checking the compliance overview, allowing filtering by scan, provider or compliance framework ID.
  name: Prowler Compliance Overview API
  slug: prowler-compliance-overview-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The cross-account-compliance-overviews API from Prowler, for cross-account-compliance-overviews.
  name: Prowler Cross Account Compliance Overviews API
  slug: prowler-cross-account-compliance-overviews-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The cross-provider-compliance-overviews API from Prowler, for cross-provider-compliance-overviews.
  name: Prowler Cross Provider Compliance Overviews API
  slug: prowler-cross-provider-compliance-overviews-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing findings, allowing retrieval and filtering of findings that result from scans.
  name: Prowler Finding API
  slug: prowler-finding-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Finding Groups API from Prowler, for finding groups.
  name: Prowler Finding Groups API
  slug: prowler-finding-groups-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Finding Triage API from Prowler, for finding triage.
  name: Prowler Finding Triage API
  slug: prowler-finding-triage-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing third-party integrations, including registration, configuration, retrieval, and deletion of integrations such as S3, JIRA, or other services.
  name: Prowler Integration API
  slug: prowler-integration-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for tenant invitations management, allowing retrieval and filtering of invitations, creating new invitations, accepting and revoking them.
  name: Prowler Invitation API
  slug: prowler-invitation-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Issue API from Prowler, for issue.
  name: Prowler Issue API
  slug: prowler-issue-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing Lighthouse AI configurations, including creation, retrieval, updating, and deletion of configurations such as OpenAI keys, models, and business context.
  name: Prowler Lighthouse AI API
  slug: prowler-lighthouse-ai-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for simple mute rules management. These can be used as an alternative to the Mutelist Processor if you need to mute specific findings across your tenant with a specific reason.
  name: Prowler Mute Rules API
  slug: prowler-mute-rules-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for retrieving aggregated summaries of resources from the system.
  name: Prowler Overview API
  slug: prowler-overview-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Private Cloud API from Prowler, for private cloud.
  name: Prowler Private Cloud API
  slug: prowler-private-cloud-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing post-processors used to process Prowler findings, including registration, configuration, and deletion of post-processing actions.
  name: Prowler Processor API
  slug: prowler-processor-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing providers (AWS, GCP, Azure, etc...).
  name: Prowler Provider API
  slug: prowler-provider-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing provider groups.
  name: Prowler Provider Group API
  slug: prowler-provider-group-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The providers API from Prowler, for providers.
  name: Prowler Providers API
  slug: prowler-providers-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Prowler Realtime API from Prowler, for prowler realtime.
  name: Prowler Prowler Realtime API
  slug: prowler-prowler-realtime-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The realtime-actions API from Prowler, for realtime-actions.
  name: Prowler Realtime Actions API
  slug: prowler-realtime-actions-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The realtime-credentials API from Prowler, for realtime-credentials.
  name: Prowler Realtime Credentials API
  slug: prowler-realtime-credentials-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The realtime-events API from Prowler, for realtime-events.
  name: Prowler Realtime Events API
  slug: prowler-realtime-events-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The realtime-frameworks API from Prowler, for realtime-frameworks.
  name: Prowler Realtime Frameworks API
  slug: prowler-realtime-frameworks-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The realtime-insights API from Prowler, for realtime-insights.
  name: Prowler Realtime Insights API
  slug: prowler-realtime-insights-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The realtime-notification-targets API from Prowler, for realtime-notification-targets.
  name: Prowler Realtime Notification Targets API
  slug: prowler-realtime-notification-targets-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The realtime-remediations API from Prowler, for realtime-remediations.
  name: Prowler Realtime Remediations API
  slug: prowler-realtime-remediations-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Registry API from Prowler, for registry.
  name: Prowler Registry API
  slug: prowler-registry-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The Registry / Artifacts API from Prowler, for registry / artifacts.
  name: Prowler Registry / Artifacts API
  slug: prowler-registry-artifacts-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing resources discovered by scans, allowing retrieval and filtering of resource information.
  name: Prowler Resource API
  slug: prowler-resource-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing RBAC roles within tenants, allowing creation, retrieval, updating, and deletion of role configurations and permissions.
  name: Prowler Role API
  slug: prowler-role-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for Single Sign-On authentication management via SAML for seamless user authentication.
  name: Prowler SAML API
  slug: prowler-saml-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for triggering manual scans and viewing scan results.
  name: Prowler Scan API
  slug: prowler-scan-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing scan schedules, allowing configuration of automated scans with different scheduling options.
  name: Prowler Schedule API
  slug: prowler-schedule-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for task management, allowing retrieval of task status and revoking tasks that have not started.
  name: Prowler Task API
  slug: prowler-task-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: The tasks API from Prowler, for tasks.
  name: Prowler Tasks API
  slug: prowler-tasks-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing tenants, along with their memberships.
  name: Prowler Tenant API
  slug: prowler-tenant-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for token management, including obtaining a new token and refreshing an existing token for authentication purposes.
  name: Prowler Token API
  slug: prowler-token-api
- baseURL: https://api.prowler.com/api/v1
  baseurl_source: declared
  description: Endpoints for managing user accounts.
  name: Prowler User API
  slug: prowler-user-api
artifact_total: 76
asyncapis:
- description: ''
  name: Prowler Webhooks
  slug: prowler-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/prowler/agentic-access/prowler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prowler-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/prowler/plans/prowler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prowler-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prowler/rules/prowler-rules.yml
  title: ''
  type: Spectral
  url: rules/prowler-rules.yml
- group: design
  href: https://artifacts.apis.io/prowler/json-ld/prowler-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prowler-context.jsonld
- group: design
  href: https://artifacts.apis.io/prowler/vocabulary/prowler-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prowler-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prowler/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prowler/asyncapi/prowler-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/prowler-webhooks.yml
- group: design
  href: https://artifacts.apis.io/prowler/data-model/prowler-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prowler-data-model.yml
- group: build
  href: https://artifacts.apis.io/prowler/cli/prowler-cli.yml
  title: ''
  type: CLI
  url: cli/prowler-cli.yml
- group: operate
  href: https://artifacts.apis.io/prowler/changelog/prowler-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/prowler-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://prowler.com/security
- group: auth
  href: https://artifacts.apis.io/prowler/authentication/prowler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prowler-authentication.yml
- group: design
  href: https://artifacts.apis.io/prowler/errors/prowler-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prowler-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prowler/conformance/prowler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prowler-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prowler/llms/prowler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prowler-llms.txt
- group: other
  href: https://artifacts.apis.io/prowler/a2a/prowler-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/prowler-a2a.yml
- group: auth
  href: https://artifacts.apis.io/prowler/well-known/prowler-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prowler-support-security.txt
- group: auth
  href: https://artifacts.apis.io/prowler/well-known/prowler-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prowler-security.txt
- group: auth
  href: https://artifacts.apis.io/prowler/well-known/prowler-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/prowler-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/prowler/well-known/prowler-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prowler-well-known.yml
- group: other
  href: https://artifacts.apis.io/prowler/hosts/prowler-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prowler-hosts.yml
- group: other
  href: https://artifacts.apis.io/prowler/vendors/prowler-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/prowler-vendors.yml
- group: build
  href: https://artifacts.apis.io/prowler/packages/prowler-packages.yml
  title: ''
  type: SDKs
  url: packages/prowler-packages.yml
- group: build
  href: https://artifacts.apis.io/prowler/packages/prowler-packages.yml
  title: ''
  type: Packages
  url: packages/prowler-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prowler.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.prowler.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prowler.com/
- group: start
  title: ''
  type: SignUp
  url: https://cloud.prowler.com/sign-up
- group: auth
  title: ''
  type: Security
  url: https://prowler.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prowler.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.prowler.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://prowler.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://prowler.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.prowler.com/getting-started/products/index
- group: docs
  title: ''
  type: Documentation
  url: https://docs.prowler.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.prowler.com\
- group: docs
  title: ''
  type: APIReference
  url: https://api.prowler.com/api/v1/docs
- group: auth
  href: https://artifacts.apis.io/prowler/security/prowler-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prowler-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/prowler/security/prowler-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/prowler-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/prowler/security/prowler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prowler-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prowler.com/
created: '2026-12-20'
description: Prowler is an open‑source cloud security platform that provides continuous compliance, risk assessment, and hardening across AWS, Azure, Google Cloud, Kubernetes and SaaS applications. Founded in 2016, the company offers a free CLI, a cloud‑hosted service, AI‑driven agents, and a marketplace of integrations, serving millions of engineers worldwide.
image: https://cdn.prod.website-files.com/68c4ec3f9fb7b154fbcb6e36/6ab69d86a1351b8a0515c9ca_og-home-v3.png
json_schemas:
- name: IntegrationCreateRequest
  property_count: 1
  slug: prowler-integration-create-request
- name: PatchedProviderSecretUpdateRequest
  property_count: 1
  slug: prowler-patched-provider-secret-update-request
- name: PatchedRoleUpdateRequest
  property_count: 1
  slug: prowler-patched-role-update-request
- name: ProviderSecretCreateRequest
  property_count: 1
  slug: prowler-provider-secret-create-request
- name: RoleCreateRequest
  property_count: 1
  slug: prowler-role-create-request
- name: Scan
  property_count: 4
  slug: prowler-scan
jsonld:
- class_count: 120
  name: Prowler Context
  property_count: 5
  slug: prowler-context
layout: provider
modified: '2026-12-20'
name: Prowler
nav: Providers
network: true
overview: 'Prowler publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 56 APIs, including API Keys API, Attack Paths API, Billing API, and 53 more. Tagged areas include Cloud Security, Compliance, Identity, AI Agents, and Open Source.


  The Prowler catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Prowler''s developer surface includes CLI, changelog, authentication, support, signup flow, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: Prowler Plans Pricing
  plan_count: 3
  slug: prowler-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Prowler API Rules
  rule_count: 50
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 12
  slug: prowler-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 62.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.48
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 64.4
    developer_ergonomics: 73.8
    discoverability: 83.9
    operational_transparency: 45.2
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
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 56
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Prowler Authentication
  slug: prowler-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Prowler Domain Security
  slug: prowler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Prowler Vulnerability Disclosure
  slug: prowler-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Prowler Trust Center
  slug: prowler-trust-center
  summary_line: SOC 2
skill_count: 5
skills:
- name: prowler-billing-activate-subscription-and-forecast
  slug: prowler-billing-activate-subscription-and-forecast
  url: https://artifacts.apis.io/prowler/skills/prowler-billing-activate-subscription-and-forecast.md
- name: prowler-create-provider-with-secret
  slug: prowler-create-provider-with-secret
  url: https://artifacts.apis.io/prowler/skills/prowler-create-provider-with-secret.md
- name: prowler-integration-send-jira-findings
  slug: prowler-integration-send-jira-findings
  url: https://artifacts.apis.io/prowler/skills/prowler-integration-send-jira-findings.md
- name: prowler-tenant-create-and-list-memberships
  slug: prowler-tenant-create-and-list-memberships
  url: https://artifacts.apis.io/prowler/skills/prowler-tenant-create-and-list-memberships.md
- name: prowler-user-register-and-get
  slug: prowler-user-register-and-get
  url: https://artifacts.apis.io/prowler/skills/prowler-user-register-and-get.md
slug: prowler
tags:
- Cloud Security
- Compliance
- Identity
- AI Agents
- Open Source
- Private Cloud
website: https://prowler.com/
---
