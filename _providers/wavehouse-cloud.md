---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: true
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 69.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 208
  human_in_the_loop: 30
  name: WaveHouse Cloud Agentic Access
  operation_count: 382
  slug: wavehouse-cloud-agentic-access
  summary_line: 382 operations · 208 acting · 30 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'Programmatic API-key management: issue, list, scope to projects, and revoke keys. The raw secret is returned ONCE at creation. Managed from the console (session-only).'
  name: WaveHouse Cloud API Keys API
  slug: wavehouse-cloud-api-keys-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'The customer sign-in flow: login, callback, logout.'
  name: WaveHouse Cloud Auth API
  slug: wavehouse-cloud-auth-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: An org's plan, subscription, invoices, add-ons and usage.
  name: WaveHouse Cloud Billing API
  slug: wavehouse-cloud-billing-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'The engine DATA surface — a server-side proxy to the WaveHouse engine serving a project: schema discovery, structured + raw SQL query, saved-query execution and stream reads. The primary programmatic '
  name: WaveHouse Cloud Engine API
  slug: wavehouse-cloud-engine-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: Bulk exports of a project's tables.
  name: WaveHouse Cloud Exports API
  slug: wavehouse-cloud-exports-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'Bulk imports into a project: plan, start, follow, cancel.'
  name: WaveHouse Cloud Imports API
  slug: wavehouse-cloud-imports-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: Team invitations to an org.
  name: WaveHouse Cloud Invites API
  slug: wavehouse-cloud-invites-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'The signed-in user: identity, the orgs they belong to, profile, and account deletion.'
  name: WaveHouse Cloud Me API
  slug: wavehouse-cloud-me-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: An org's members and their roles.
  name: WaveHouse Cloud Members API
  slug: wavehouse-cloud-members-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'An org: create, read, rename, delete, icon, sign-in policy, ownership, and the enterprise SSO/SCIM Admin Portal link.'
  name: WaveHouse Cloud Orgs API
  slug: wavehouse-cloud-orgs-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: The public price list.
  name: WaveHouse Cloud Plans API
  slug: wavehouse-cloud-plans-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'A project, addressed by its project_id: settings, policy, data-plane auth, ClickHouse, stats and dead letters.'
  name: WaveHouse Cloud Projects API
  slug: wavehouse-cloud-projects-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'Credential-free routes: liveness, waitlist, newsletter, ticket-notification opt-out.'
  name: WaveHouse Cloud Public API
  slug: wavehouse-cloud-public-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'A project''s engine settings: roles, grants, access, saved queries, table configs and the configuration sections, their revisions and status, and the project''s audit trail.'
  name: WaveHouse Cloud Settings API
  slug: wavehouse-cloud-settings-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: The console's read token for an org's own request and usage telemetry.
  name: WaveHouse Cloud Telemetry API
  slug: wavehouse-cloud-telemetry-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: Support tickets and the problem/capability reports filed onto them.
  name: WaveHouse Cloud Tickets API
  slug: wavehouse-cloud-tickets-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'Moving a project to another org: the offer, its limits, and redeeming it.'
  name: WaveHouse Cloud Transfers API
  slug: wavehouse-cloud-transfers-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: 'UDP ingest: the endpoint, devices and their keys, and rejected datagrams.'
  name: WaveHouse Cloud Udp API
  slug: wavehouse-cloud-udp-api
- baseURL: https://api.wavehouse.cloud
  baseurl_source: declared
  description: Inbound provider webhooks (the identity mirror, Stripe subscription sync). Authenticated by the signed request body, not a user credential.
  name: WaveHouse Cloud Webhooks API
  slug: wavehouse-cloud-webhooks-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/wavehouse-cloud/capabilities/wavehouse-cloud-capability-edges.yml
  title: WaveHouse Cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/wavehouse-cloud-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wavehouse-cloud/agentic-access/wavehouse-cloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wavehouse-cloud-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wavehouse-cloud/rules/wavehouse-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/wavehouse-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/wavehouse-cloud/json-ld/wavehouse-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wavehouse-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/wavehouse-cloud/vocabulary/wavehouse-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wavehouse-cloud-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wavehouse-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wavehouse-cloud/data-model/wavehouse-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wavehouse-cloud-data-model.yml
- group: design
  href: https://artifacts.apis.io/wavehouse-cloud/conventions/wavehouse-cloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wavehouse-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/wavehouse-cloud/conventions/wavehouse-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wavehouse-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/wavehouse-cloud/errors/wavehouse-cloud-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wavehouse-cloud-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wavehouse-cloud/conformance/wavehouse-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wavehouse-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wavehouse-cloud/llms/wavehouse-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wavehouse-cloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/wavehouse-cloud/well-known/wavehouse-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wavehouse-cloud-security.txt
- group: agent
  href: https://artifacts.apis.io/wavehouse-cloud/well-known/wavehouse-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wavehouse-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/wavehouse-cloud/hosts/wavehouse-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wavehouse-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/wavehouse-cloud/vendors/wavehouse-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wavehouse-cloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wavehouse.cloud/terms
- group: auth
  title: ''
  type: Security
  url: https://wavehouse.cloud/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wavehouse.cloud/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://wavehouse.cloud/blog/tags/changelog
- group: company
  title: ''
  type: Blog
  url: https://wavehouse.cloud/blog
- group: auth
  href: https://artifacts.apis.io/wavehouse-cloud/authentication/wavehouse-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wavehouse-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wavehouse-cloud/security/wavehouse-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wavehouse-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wavehouse-cloud/security/wavehouse-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wavehouse-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wavehouse.cloud/
created: '2026-11-28'
description: WaveHouse Cloud provides a managed platform that runs ClickHouse® and the open‑source WaveHouse gateway, delivering real‑time analytics APIs without the operational overhead of self‑hosting. The service offers scalable, secure, and performant data pipelines, with a developer‑friendly console, API access, and integrations for modern applications. WaveHouse Cloud emphasizes data privacy, security, and compliance, supporting enterprise workloads and providing detailed monitoring and analytics tools.
image: https://wavehouse.cloud/branding/og.png
json_schemas:
- name: CreateUDPDeviceOutput
  property_count: 18
  slug: wavehouse-cloud-create-udpdevice-output
- name: ExternalClickHouseConfigView
  property_count: 18
  slug: wavehouse-cloud-external-click-house-config-view
- name: ExternalClickHouseSwitchInput
  property_count: 19
  slug: wavehouse-cloud-external-click-house-switch-input
- name: GrantPatchInput
  property_count: 2
  slug: wavehouse-cloud-grant-patch-input
- name: UDPDeviceReadView
  property_count: 24
  slug: wavehouse-cloud-udpdevice-read-view
- name: UDPExampleView
  property_count: 25
  slug: wavehouse-cloud-udpexample-view
jsonld:
- class_count: 120
  name: Wavehouse Cloud Context
  property_count: 277
  slug: wavehouse-cloud-context
layout: provider
modified: '2026-11-28'
name: WaveHouse Cloud
nav: Providers
network: true
overview: 'WaveHouse Cloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including API Keys API, Auth API, Billing API, and 16 more. Tagged areas include Cloud, Analytics, ClickHouse, Managed Service, and Real-Time.


  The WaveHouse Cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  WaveHouse Cloud''s developer surface includes changelog, engineering blog, authentication, and 22 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: WaveHouse Cloud API Rules
  rule_count: 66
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 12
  slug: wavehouse-cloud-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 40.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.41
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 79.0
    developer_ergonomics: 15.7
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: WaveHouse Cloud Authentication
  slug: wavehouse-cloud-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: WaveHouse Cloud Domain Security
  slug: wavehouse-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: WaveHouse Cloud Vulnerability Disclosure
  slug: wavehouse-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: wavehouse-cloud-ingest-and-query
  slug: wavehouse-cloud-ingest-and-query
  url: https://artifacts.apis.io/wavehouse-cloud/skills/wavehouse-cloud-ingest-and-query.md
- name: wavehouse-cloud-subscribe-newsletter
  slug: wavehouse-cloud-subscribe-newsletter
  url: https://artifacts.apis.io/wavehouse-cloud/skills/wavehouse-cloud-subscribe-newsletter.md
- name: wavehouse-cloud-transfer-project
  slug: wavehouse-cloud-transfer-project
  url: https://artifacts.apis.io/wavehouse-cloud/skills/wavehouse-cloud-transfer-project.md
- name: wavehouse-cloud-update-billing-address
  slug: wavehouse-cloud-update-billing-address
  url: https://artifacts.apis.io/wavehouse-cloud/skills/wavehouse-cloud-update-billing-address.md
slug: wavehouse-cloud
tags:
- Cloud
- Analytics
- ClickHouse
- Managed Service
- Real-Time
website: https://wavehouse.cloud/
---
