---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Parsec Agentic Access
  operation_count: 42
  slug: parsec-agentic-access
  summary_line: 42 operations · 26 acting
api_count: 1
apis:
- baseURL: https://api.parsec.app
  baseurl_source: declared
  description: The App Rule API from Parsec — 3 operation(s) for app rule.
  name: Parsec App Rule API
  phrasing_intents:
  - id: getAppRules
    intent: List app rules for a team
    question: Which applications are allowed or blocked on my team's machines?
  - id: assignAppRule
    intent: Assign an app rule to members and machines
    question: How do I allow a specific application on team machines?
  - id: unassignAppRule
    intent: Remove an app rule from members and machines
    question: How do I stop blocking an application on team machines?
  phrasing_ops: 3
  slug: parsec-app-rule-api
- baseURL: https://api.parsec.app
  baseurl_source: declared
  description: The Audit Log API from Parsec — 2 operation(s) for audit log.
  name: Parsec Audit Log API
  phrasing_intents:
  - id: getAuditLogEvents
    intent: List audit log events (v1)
    question: Who changed team settings in Parsec recently?
  - id: listAuditLogEvents
    intent: List audit log events (v2, cursor-paginated)
    question: Can I page through the audit log with a cursor?
  phrasing_ops: 2
  slug: parsec-audit-log-api
- baseURL: https://api.parsec.app
  baseurl_source: declared
  description: The Group API from Parsec — 7 operation(s) for group.
  name: Parsec Group API
  phrasing_intents:
  - id: getTeamGroups
    intent: List a team's groups
    question: Which groups exist in my Parsec team?
  - id: createTeamGroup
    intent: Create a team group
    question: How do I create a new group for my team?
  - id: getTeamGroup
    intent: Get a team group
    question: What are the details of one team group?
  - id: updateTeamGroup
    intent: Update a team group
    question: Can I rename or edit a team group?
  - id: deleteTeamGroup
    intent: Delete a team group
    question: How do I remove a team group?
  - id: getTeamGroupMembers
    intent: List a team group's members
    question: Who belongs to a particular team group?
  - id: assignTeamGroupMembers
    intent: Add members to a team group
    question: How do I add users to a team group?
  - id: removeTeamGroupMembers
    intent: Remove members from a team group
    question: How do I take users out of a team group?
  phrasing_ops: 12
  slug: parsec-group-api
- baseURL: https://api.parsec.app
  baseurl_source: declared
  description: The Guest Access Invite API from Parsec — 4 operation(s) for guest access invite.
  name: Parsec Guest Access Invite API
  phrasing_intents:
  - id: getGuestAccessInvites
    intent: List guest access invites
    question: Which guest access invites have been issued to external guests?
  - id: createGuestAccessInvite
    intent: Create a guest access invite
    question: How do I send a time-limited invite for a guest to access a team machine?
  - id: getGuestAccessInvite
    intent: Get a guest access invite
    question: What are the details of one guest access invite?
  - id: updateGuestAccessInvite
    intent: Update a guest access invite
    question: Can I change the expiry of an existing guest access invite?
  - id: cancelGuestAccessInvite
    intent: Cancel a guest access invite
    question: How do I revoke a guest access invite before it's used?
  - id: kickGuestAccessGuest
    intent: Disconnect a guest from their machine
    question: Can I kick a guest off their host machine right away?
  - id: getGuestAccessInviteCredits
    intent: Check remaining guest invite credits
    question: How many guest access invites does my team have left?
  phrasing_ops: 7
  slug: parsec-guest-access-invite-api
- baseURL: https://api.parsec.app
  baseurl_source: declared
  description: The Machine API from Parsec — 4 operation(s) for machine.
  name: Parsec Machine API
  phrasing_intents:
  - id: getTeamMachines
    intent: List team computers
    question: Which computers are in my Parsec team?
  - id: getTeamMachine
    intent: Get a team computer
    question: What is the status of one computer in my team?
  - id: updateTeamMachine
    intent: Update a team computer
    question: Can I rename or reconfigure a computer in my team?
  - id: deleteTeamMachine
    intent: Delete a team computer
    question: How do I remove a computer from my team?
  - id: setTeamMachineAssignment
    intent: Assign a computer to a user or group
    question: How do I assign a team computer to a user?
  - id: removeTeamMachineAssignment
    intent: Unassign a computer
    question: How do I unassign a computer from a user?
  - id: createTeamMachineAssignment
    intent: Assign a computer to a user or group (deprecated)
    question: Is the old create-assignment call still supported?
  - id: kickUserFromMachine
    intent: Kick a user off a computer
    question: How do I disconnect a user from a team computer?
  phrasing_ops: 8
  slug: parsec-machine-api
- baseURL: https://api.parsec.app
  baseurl_source: declared
  description: The Member API from Parsec — 2 operation(s) for member.
  name: Parsec Member API
  phrasing_intents:
  - id: getTeamMembers
    intent: List team members
    question: Who are the members of my Parsec team?
  - id: getTeamMember
    intent: Get a team member
    question: What are the details of one team member?
  - id: removeTeamMember
    intent: Remove a team member
    question: How do I remove someone from my team?
  phrasing_ops: 3
  slug: parsec-member-api
- baseURL: https://api.parsec.app
  baseurl_source: declared
  description: The Member Invite API from Parsec — 3 operation(s) for member invite.
  name: Parsec Member Invite API
  phrasing_intents:
  - id: getTeamInvites
    intent: List team member invites
    question: Which team member invites have been sent out?
  - id: createTeamInvites
    intent: Invite members to a team
    question: How do I invite new people to my Parsec for Teams team?
  - id: updateTeamInvites
    intent: Update team member invites
    question: Can I change the details of existing team invites?
  - id: cancelTeamInvites
    intent: Cancel outstanding team invites
    question: Can I withdraw invites that haven't been accepted yet?
  - id: resendTeamInvites
    intent: Resend all pending member invites
    question: How do I resend invites to everyone who hasn't accepted their team membership?
  phrasing_ops: 5
  slug: parsec-member-invite-api
- baseURL: https://api.parsec.app
  baseurl_source: declared
  description: The Relay API from Parsec — 2 operation(s) for relay.
  name: Parsec Relay API
  phrasing_intents:
  - id: getRelays
    intent: List a team's relays
    question: Which relays are connected to my Parsec team?
  - id: updateRelay
    intent: Update a team relay
    question: How do I rename or reconfigure a relay on my team?
  phrasing_ops: 2
  slug: parsec-relay-api
artifact_total: 30
collections:
- collection_type: open
  name: Parsec Teams App Rule API
  slug: open-parsec-app-rule-api
- collection_type: open
  name: Parsec Teams App Rule Audit Log API
  slug: open-parsec-audit-log-api
- collection_type: open
  name: Parsec Teams App Rule Group API
  slug: open-parsec-group-api
- collection_type: open
  name: Parsec Teams App Rule Guest Access Invite API
  slug: open-parsec-guest-access-invite-api
- collection_type: open
  name: Parsec Teams App Rule Machine API
  slug: open-parsec-machine-api
- collection_type: open
  name: Parsec Teams App Rule Member API
  slug: open-parsec-member-api
- collection_type: open
  name: Parsec Teams App Rule Member Invite API
  slug: open-parsec-member-invite-api
- collection_type: open
  name: Parsec Teams App Rule Relay API
  slug: open-parsec-relay-api
common:
- group: commercial
  href: https://artifacts.apis.io/parsec/plans/parsec-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parsec-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.parsec.app/
- group: other
  href: https://artifacts.apis.io/parsec/capabilities/parsec-capability-edges.yml
  title: Parsec Business Capability Map
  type: CapabilityMap
  url: capabilities/parsec-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://parsec.app/docs/teams-api
- group: docs
  title: ''
  type: Documentation
  url: https://parsec.app/docs/teams-api
- group: docs
  title: ''
  type: APIReference
  url: https://parsec.app/docs/teams-api
- group: operate
  title: ''
  type: Support
  url: https://support.parsec.app
- group: company
  title: ''
  type: Blog
  url: https://parsec.app/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/parsec-cloud
- group: commercial
  title: ''
  type: Pricing
  url: https://parsec.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dash.parsec.app/signup
- group: start
  title: ''
  type: Login
  url: https://dash.parsec.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://parsec.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unity.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parsec.app
- group: operate
  title: ''
  type: ChangeLog
  url: https://parsec.app/changelog
- group: auth
  title: ''
  type: Security
  url: https://parsec.app/security
- group: auth
  title: ''
  type: Compliance
  url: https://parsec.app/security
- group: docs
  href: https://artifacts.apis.io/parsec/openapi/_original/parsec-teams-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/parsec-teams-openapi.yml
- group: auth
  href: https://artifacts.apis.io/parsec/authentication/parsec-authentication.yml
  title: ''
  type: Authentication
  url: authentication/parsec-authentication.yml
- group: design
  href: https://artifacts.apis.io/parsec/conventions/parsec-conventions.yml
  title: ''
  type: Conventions
  url: conventions/parsec-conventions.yml
- group: operate
  href: https://artifacts.apis.io/parsec/rate-limits/parsec-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/parsec-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/parsec/errors/parsec-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/parsec-problem-types.yml
- group: design
  href: https://artifacts.apis.io/parsec/lifecycle/parsec-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/parsec-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://parsec.app/changelog
- group: design
  href: https://artifacts.apis.io/parsec/conformance/parsec-conformance.yml
  title: ''
  type: Conformance
  url: conformance/parsec-conformance.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://parsec.app/security
- group: auth
  href: https://artifacts.apis.io/parsec/security/parsec-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parsec-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parsec/security/parsec-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parsec-domain-security.yml
- group: design
  href: https://artifacts.apis.io/parsec/data-model/parsec-data-model.yml
  title: ''
  type: DataModel
  url: data-model/parsec-data-model.yml
- group: agent
  href: https://artifacts.apis.io/parsec/mcp/parsec-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/parsec-mcp.yml
- group: agent
  href: https://artifacts.apis.io/parsec/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/parsec/agentic-access/parsec-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/parsec-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/parsec/overlays/parsec-teams-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/parsec-teams-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/parsec/llms/parsec-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parsec-llms.txt
- group: operate
  href: https://artifacts.apis.io/parsec/changelog/parsec-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/parsec-changelog.yml
- group: other
  href: https://artifacts.apis.io/parsec/compliance/parsec-compliance.yml
  title: ''
  type: Attestations
  url: compliance/parsec-compliance.yml
created: '2026-07-17'
description: Parsec is a high-performance, low-latency remote desktop and interactive video streaming product, now a Unity company, used to access graphics-intensive and latency-sensitive applications from anywhere across any device. Its peer-to-peer architecture streams in silky-smooth high definition and is used by game studios (EA, Ubisoft, Blizzard, Square Enix), film/TV, animation, broadcast and architecture teams. Parsec for Teams adds organization-wide administration, and the Parsec for Teams API exposes that admin surface — managing members, groups, team machines (computers), time-limited guest access, application rules, relays, and the team audit log — authenticated with an API key presented as an HTTP Bearer token and governed by a granular team permission model.
finops:
- has_sources: true
  method: derived
  name: Parsec Finops
  primary_unit: user
  service_category: ''
  slug: parsec-finops
  template: false
image: https://parsec.app/_next/static/media/opengraph.60ec26bf.png
layout: provider
modified: '2026-07-20'
name: Parsec
nav: Providers
network: true
overview: 'Parsec publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including App Rule API, Audit Log API, Group API, and 5 more. Tagged areas include Company, Remote Desktop, Cloud Gaming, Streaming, and Virtual Desktop.


  The Parsec catalog on APIs.io includes 1 Spectral governance ruleset.


  Parsec''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, changelog, and 30 more developer resources.'
plans:
- name: Parsec Plans Pricing
  plan_count: 6
  slug: parsec-plans-pricing
- name: Parsec Price Estimates
  plan_count: 0
  slug: parsec-price-estimates
random_paper: 38
rate_limits:
- limit_count: 1
  name: Parsec Rate Limits
  slug: parsec-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Parsec API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: parsec-rules
score:
  band: strong
  composite: 62.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.74
  coverage:
    artifact_dirs: 32
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 31.8
    contract_quality: 59.3
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 61.9
  previous_composite: 62.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/parsec/parsec-2026-08-07T191456.png
security:
- kind: authentication
  name: Parsec Authentication
  slug: parsec-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Parsec Domain Security
  slug: parsec-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Parsec Vulnerability Disclosure
  slug: parsec-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Parsec Trust Center
  slug: parsec-trust-center
  summary_line: SOC 2 Type 2
skill_count: 4
skills:
- name: Pull the team audit log
  slug: parsec-audit-log
  url: https://artifacts.apis.io/parsec/skills/parsec-audit-log.md
- name: Issue time-limited guest access
  slug: parsec-guest-access
  url: https://artifacts.apis.io/parsec/skills/parsec-guest-access.md
- name: Invite and organize a team member
  slug: parsec-onboard-team-member
  url: https://artifacts.apis.io/parsec/skills/parsec-onboard-team-member.md
- name: Provision and assign a team machine
  slug: parsec-provision-machine-access
  url: https://artifacts.apis.io/parsec/skills/parsec-provision-machine-access.md
slug: parsec
tags:
- Company
- Remote Desktop
- Cloud Gaming
- Streaming
- Virtual Desktop
- Team Management
- Developer Tools
- Gaming
website: https://www.parsec.app/
---
