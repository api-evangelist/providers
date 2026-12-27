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
    error_semantics: false
    event_surface_described: verified
    idempotency: false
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
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 45
  human_in_the_loop: 0
  name: SysAid Agentic Access
  operation_count: 75
  slug: sysaid-agentic-access
  summary_line: 75 operations · 45 acting
api_count: 1
apis:
- description: REST API for managing SysAid service records (incidents, requests, problems, changes), users, assets, and SLAs. Authentication uses Client Credentials to mint short-lived application access tokens (de
  name: SysAid REST API
  slug: rest-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Activities API from SysAid — 4 operation(s) for activities.
  name: SysAid Activities API
  slug: sysaid-activities-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Agents API from SysAid — 8 operation(s) for agents.
  name: SysAid Agents API
  slug: sysaid-agents-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Assets API from SysAid — 5 operation(s) for assets.
  name: SysAid Assets API
  slug: sysaid-assets-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Attachments API from SysAid — 2 operation(s) for attachments.
  name: SysAid Attachments API
  slug: sysaid-attachments-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Auth API from SysAid — 4 operation(s) for auth.
  name: SysAid Auth API
  slug: sysaid-auth-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Companies API from SysAid — 5 operation(s) for companies.
  name: SysAid Companies API
  slug: sysaid-companies-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Groups API from SysAid — 4 operation(s) for groups.
  name: SysAid Groups API
  slug: sysaid-groups-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The LicenseManager API from SysAid — 2 operation(s) for licensemanager.
  name: SysAid LicenseManager API
  slug: sysaid-licensemanager-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The ServiceRecords API from SysAid — 6 operation(s) for servicerecords.
  name: SysAid ServiceRecords API
  slug: sysaid-servicerecords-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Templates API from SysAid — 3 operation(s) for templates.
  name: SysAid Templates API
  slug: sysaid-templates-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Utilities API from SysAid — 3 operation(s) for utilities.
  name: SysAid Utilities API
  slug: sysaid-utilities-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Webhooks API from SysAid — 5 operation(s) for webhooks.
  name: SysAid Webhooks API
  slug: sysaid-webhooks-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The CIs API from SysAid — 9 operation(s) for cis.
  name: SysAid C Is API
  slug: sysaid-cis-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Action Items API from SysAid, for action items.
  name: SysAid Action Items API
  slug: sysaid-action-items-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The End Users API from SysAid, for end users.
  name: SysAid End Users API
  slug: sysaid-end-users-api
- baseURL: https://your-account.sysaidit.com
  baseurl_source: declared
  description: The Related Items API from SysAid, for related items.
  name: SysAid Related Items API
  slug: sysaid-related-items-api
artifact_total: 47
asyncapis:
- description: ''
  name: Sysaid Webhooks
  slug: sysaid-webhooks
collections:
- collection_type: open
  name: SysAid REST ActionItems API
  slug: open-sysaid-actionitems-api
- collection_type: open
  name: SysAid REST ActionItems Activities API
  slug: open-sysaid-activities-api
- collection_type: open
  name: SysAid REST ActionItems Agents API
  slug: open-sysaid-agents-api
- collection_type: open
  name: SysAid REST ActionItems Assets API
  slug: open-sysaid-assets-api
- collection_type: open
  name: SysAid REST ActionItems Attachments API
  slug: open-sysaid-attachments-api
- collection_type: open
  name: SysAid REST ActionItems Auth API
  slug: open-sysaid-auth-api
- collection_type: open
  name: SysAid REST ActionItems CIs API
  slug: open-sysaid-cis-api
- collection_type: open
  name: SysAid REST ActionItems Companies API
  slug: open-sysaid-companies-api
- collection_type: open
  name: SysAid REST ActionItems EndUsers API
  slug: open-sysaid-endusers-api
- collection_type: open
  name: SysAid REST ActionItems Groups API
  slug: open-sysaid-groups-api
- collection_type: open
  name: SysAid REST ActionItems LicenseManager API
  slug: open-sysaid-licensemanager-api
- collection_type: open
  name: SysAid REST ActionItems RelatedItems API
  slug: open-sysaid-relateditems-api
- collection_type: open
  name: SysAid REST ActionItems ServiceRecords API
  slug: open-sysaid-servicerecords-api
- collection_type: open
  name: SysAid REST ActionItems Templates API
  slug: open-sysaid-templates-api
- collection_type: open
  name: SysAid REST ActionItems Utilities API
  slug: open-sysaid-utilities-api
- collection_type: open
  name: SysAid REST ActionItems Webhooks API
  slug: open-sysaid-webhooks-api
- collection_type: open
  name: SysAid REST API
  slug: open-sysaid
common:
- group: commercial
  href: https://artifacts.apis.io/sysaid/plans/sysaid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sysaid-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sysaid/rules/sysaid-rules.yml
  title: ''
  type: Spectral
  url: rules/sysaid-rules.yml
- group: design
  href: https://artifacts.apis.io/sysaid/vocabulary/sysaid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sysaid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sysaid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sysaid/asyncapi/sysaid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sysaid-webhooks.yml
- group: design
  href: https://artifacts.apis.io/sysaid/conventions/sysaid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sysaid-conventions.yml
- group: design
  href: https://artifacts.apis.io/sysaid/conformance/sysaid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sysaid-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sysaid/llms/sysaid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sysaid-llms.txt
- group: other
  href: https://artifacts.apis.io/sysaid/hosts/sysaid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sysaid-hosts.yml
- group: build
  href: https://artifacts.apis.io/sysaid/integrations/sysaid-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sysaid-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sysaid/vendors/sysaid-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sysaid-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.sysaid.com/service-management/integrations/webhooks
- group: auth
  title: ''
  type: Security
  url: https://www.sysaid.com/autonomous-it-engineer/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sysaid.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.sysaid.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sysaid.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.sysaid.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://developers.sysaid.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.sysaid.com/docs/sysaid-api-overview
- group: auth
  href: https://artifacts.apis.io/sysaid/security/sysaid-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sysaid-trust-center.yml
- group: other
  href: https://artifacts.apis.io/sysaid/capabilities/sysaid-capability-edges.yml
  title: SysAid Business Capability Map
  type: X-CapabilityMap
  url: capabilities/sysaid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sysaid/agentic-access/sysaid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sysaid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sysaid/security/sysaid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sysaid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sysaid/security/sysaid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sysaid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sysaid/authentication/sysaid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sysaid-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sysaid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sysaid-technologies-ltd
- group: company
  title: ''
  type: Website
  url: https://www.sysaid.com
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.sysaid.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sysaid.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.sysaid.com/free-trial
- group: operate
  title: ''
  type: Community
  url: https://community.sysaid.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://sysaid.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.sysaid.com/feed
created: '2026-05-11'
description: SysAid is an AI-powered IT service management (ITSM) and help desk platform that helps IT teams manage tickets, assets, workflows, problem and change management, self-service portals, and automation. The platform combines a generative AI service desk with asset management, SLA tracking, and reporting. SysAid exposes a REST API with Client Credentials authentication issuing short-lived tokens for managing service records, users, assets, and more.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sysaid.png
layout: provider
modified: '2026-05-11'
name: SysAid
nav: Providers
network: true
overview: 'SysAid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Activities API, Agents API, Assets API, and 14 more. Tagged areas include ITSM, Help Desk, Asset Management, Ticketing, and Service Desk.


  The SysAid catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  SysAid''s developer surface includes changelog, API reference, getting-started guide, authentication, documentation, pricing, signup flow, and 27 more developer resources.'
plans:
- name: SysAid Plans Pricing
  plan_count: 2
  slug: sysaid-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SysAid API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: sysaid-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.38
  coverage:
    artifact_dirs: 26
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.2
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 51.5
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sysaid/sysaid-2026-06-20T194835.png
security:
- kind: authentication
  name: SysAid Authentication
  slug: sysaid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SysAid Domain Security
  slug: sysaid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SysAid Vulnerability Disclosure
  slug: sysaid-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: SysAid Trust Center
  slug: sysaid-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: sysaid-create-agent-and-assign-groups
  slug: sysaid-create-agent-and-assign-groups
  url: https://artifacts.apis.io/sysaid/skills/sysaid-create-agent-and-assign-groups.md
- name: sysaid-create-resolve-service-record
  slug: sysaid-create-resolve-service-record
  url: https://artifacts.apis.io/sysaid/skills/sysaid-create-resolve-service-record.md
- name: sysaid-end-user-create-and-assign
  slug: sysaid-end-user-create-and-assign
  url: https://artifacts.apis.io/sysaid/skills/sysaid-end-user-create-and-assign.md
- name: sysaid-manage-company
  slug: sysaid-manage-company
  url: https://artifacts.apis.io/sysaid/skills/sysaid-manage-company.md
- name: sysaid-webhook-management
  slug: sysaid-webhook-management
  url: https://artifacts.apis.io/sysaid/skills/sysaid-webhook-management.md
slug: sysaid
tags:
- ITSM
- Help Desk
- Asset Management
- Ticketing
- Service Desk
website: https://www.sysaid.com
---
