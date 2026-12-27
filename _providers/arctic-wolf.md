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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Arctic Wolf Agentic Access
  operation_count: 5
  slug: arctic-wolf-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://ticket-api.managedgw.us001-prod.arcticwolf.net
  baseurl_source: declared
  description: The Attachment API from Arctic Wolf — 1 operation(s) for attachment.
  name: Arctic Wolf Attachment API
  phrasing_intents:
  - id: getAttachment
    intent: Get a presigned URL to download a ticket attachment
    question: How do I download an attachment attached to a ticket?
  phrasing_ops: 1
  slug: arctic-wolf-attachment-api
- baseURL: https://ticket-api.managedgw.us001-prod.arcticwolf.net
  baseurl_source: declared
  description: The Comment API from Arctic Wolf — 1 operation(s) for comment.
  name: Arctic Wolf Comment API
  phrasing_intents:
  - id: addCommentToTicket
    intent: Comment on a ticket
    question: How do I leave a comment on a support ticket?
  phrasing_ops: 1
  slug: arctic-wolf-comment-api
- baseURL: https://ticket-api.managedgw.us001-prod.arcticwolf.net
  baseurl_source: declared
  description: The Ticket API from Arctic Wolf — 3 operation(s) for ticket.
  name: Arctic Wolf Ticket API
  phrasing_intents:
  - id: listTickets
    intent: List an organization's tickets
    question: What tickets are open in my organization?
  - id: getTicketById
    intent: Get a ticket's details
    question: How do I see the full details of one ticket?
  - id: closeTicket
    intent: Close a ticket
    question: How do I close a ticket once it's resolved?
  phrasing_ops: 3
  slug: arctic-wolf-ticket-api
artifact_total: 14
collections:
- collection_type: open
  name: Ticket Attachment API
  slug: open-arctic-wolf-attachment-api
- collection_type: open
  name: Ticket Attachment Comment API
  slug: open-arctic-wolf-comment-api
- collection_type: open
  name: Attachment Ticket API
  slug: open-arctic-wolf-ticket-api
common:
- group: operate
  title: ''
  type: Support
  url: https://support.arcticwolf.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.arcticwolf.com/site/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.arcticwolf.com/en/onboarding-portal
- group: design
  href: https://artifacts.apis.io/arctic-wolf/rules/arctic-wolf-rules.yml
  title: ''
  type: Spectral
  url: rules/arctic-wolf-rules.yml
- group: design
  href: https://artifacts.apis.io/arctic-wolf/json-ld/arctic-wolf-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arctic-wolf-context.jsonld
- group: design
  href: https://artifacts.apis.io/arctic-wolf/vocabulary/arctic-wolf-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arctic-wolf-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/arctic-wolf/hosts/arctic-wolf-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arctic-wolf-hosts.yml
- group: build
  href: https://artifacts.apis.io/arctic-wolf/integrations/arctic-wolf-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/arctic-wolf-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/arctic-wolf/vendors/arctic-wolf-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arctic-wolf-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://arcticwolf.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.arcticwolf.com/
- group: agent
  href: https://artifacts.apis.io/arctic-wolf/agentic-access/arctic-wolf-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arctic-wolf-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/arctic-wolf/security/arctic-wolf-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arctic-wolf-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arctic-wolf/security/arctic-wolf-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arctic-wolf-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arctic-wolf/security/arctic-wolf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arctic-wolf-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/arctic-wolf/authentication/arctic-wolf-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arctic-wolf-authentication.yml
- group: agent
  href: https://artifacts.apis.io/arctic-wolf/well-known/arctic-wolf-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arctic-wolf-well-known.yml
- group: design
  href: https://artifacts.apis.io/arctic-wolf/errors/arctic-wolf-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arctic-wolf-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arctic-wolf/conventions/arctic-wolf-conventions.yml
  title: ''
  type: Conventions
  url: conventions/arctic-wolf-conventions.yml
- group: design
  href: https://artifacts.apis.io/arctic-wolf/data-model/arctic-wolf-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arctic-wolf-data-model.yml
- group: design
  href: https://artifacts.apis.io/arctic-wolf/conformance/arctic-wolf-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arctic-wolf-conformance.yml
- group: design
  href: https://artifacts.apis.io/arctic-wolf/lifecycle/arctic-wolf-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/arctic-wolf-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/arctic-wolf/mcp/arctic-wolf-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/arctic-wolf-mcp.yml
- group: other
  href: https://artifacts.apis.io/arctic-wolf/overlays/arctic-wolf-ticket-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/arctic-wolf-ticket-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/arctic-wolf/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.arcticwolf.com/en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.arcticwolf.com/en/developer-and-oem
- group: start
  title: ''
  type: Portal
  url: https://portal.arcticwolf.com/
- group: company
  title: ''
  type: Blog
  url: https://arcticwolf.com/resources/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rtkwlf
- group: commercial
  title: ''
  type: Pricing
  url: https://arcticwolf.com/request-demo/
- group: start
  title: ''
  type: SignUp
  url: https://portal.arcticwolf.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcticwolf.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.arcticwolf.com/
- group: auth
  title: ''
  type: Compliance
  url: https://arcticwolf.com/compliance/
- group: auth
  title: ''
  type: Security
  url: https://arcticwolf.com/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/arctic-wolf/well-known/arctic-wolf-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arctic-wolf-security.txt
- group: agent
  href: https://artifacts.apis.io/arctic-wolf/llms/arctic-wolf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arctic-wolf-llms.txt
- group: other
  href: https://artifacts.apis.io/arctic-wolf/compliance/arctic-wolf-compliance.yml
  title: ''
  type: Attestations
  url: compliance/arctic-wolf-compliance.yml
coverage:
  checked: '2026-12-12'
  detail: Docs at https://docs.arcticwolf.com/ return HTTP 403, blocking access to API specifications.
  evidence:
  - status: 403
    url: https://docs.arcticwolf.com/
  reason: auth-required
  state: gated
created: '2026-07-17'
description: 'Arctic Wolf is a security operations company delivering 24x7 AI-driven managed detection and response (MDR), managed risk, incident response, and endpoint security through its cloud-native Aurora Platform and Concierge Security Team. For developers and OEM partners, Arctic Wolf exposes a set of REST and standards-based APIs via docs.arcticwolf.com and the Unified Portal: a Ticket API for programmatically listing, commenting on, and closing security tickets; a User API and Aurora Endpoint Defense API for user and endpoint management; and Threat Intelligence feed APIs (TAXII 1.1, TAXII 2.1, and a Blocklist API) for consuming indicators into your own security tooling. Authentication uses bearer JWT tokens generated from Personal API Keys in the Unified Portal, with regional service endpoints (US, EU, AU, CA pods).'
image: https://arcticwolf.com/wp-content/uploads/2021/11/AW_LOGO_REVERSE-334.png
jsonld:
- class_count: 14
  name: Arctic Wolf Context
  property_count: 31
  slug: arctic-wolf-context
layout: provider
modified: '2026-10-06'
name: Arctic Wolf
nav: Providers
network: true
overview: 'Arctic Wolf publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Attachment API, Comment API, and Ticket API. Tagged areas include Company, Security, Cybersecurity, Managed Detection and Response, and Security Operations.


  The Arctic Wolf catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Arctic Wolf''s developer surface includes support, getting-started guide, authentication, documentation, developer portal, engineering blog, pricing, and 32 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Arctic Wolf API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: arctic-wolf-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.8
      facet: regulatory
      mean: 15.1
      score: 33.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.61
  coverage:
    artifact_dirs: 35
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 67.5
    developer_ergonomics: 34.3
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/arctic-wolf/arctic-wolf-2026-07-25T201101.png
security:
- kind: authentication
  name: Arctic Wolf Authentication
  slug: arctic-wolf-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Arctic Wolf Domain Security
  slug: arctic-wolf-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Arctic Wolf Vulnerability Disclosure
  slug: arctic-wolf-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Arctic Wolf Trust Center
  slug: arctic-wolf-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 1
skills:
- name: triage-arctic-wolf-security-tickets
  slug: arctic-wolf-triage-tickets
  url: https://artifacts.apis.io/arctic-wolf/skills/arctic-wolf-triage-tickets.md
slug: arctic-wolf
tags:
- Company
- Security
- Cybersecurity
- Managed Detection and Response
- Security Operations
- Threat Intelligence
- Ticketing
- Endpoint Security
- SOC
website: https://www.arcticwolf.com/
---
