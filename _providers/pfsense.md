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
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: pfSense Agentic Access
  operation_count: 12
  slug: pfsense-agentic-access
  summary_line: 12 operations · 8 acting
api_count: 1
apis:
- description: Community-maintained REST and GraphQL API package for pfSense CE and pfSense Plus exposing 200+ endpoints under /api/v2 for firewall, interface, service, user, and system management. Authentication su
  name: pfSense REST API (pfSense-pkg-RESTAPI)
  slug: rest-api-package
- baseURL: https://pfsense.local/api/v2
  baseurl_source: declared
  description: Obtain JWT bearer tokens.
  name: pfSense Authentication API
  phrasing_intents:
  - id: createJwtToken
    intent: Get a JWT bearer token
    question: How do I authenticate as a local user and get a bearer token?
  phrasing_ops: 1
  slug: pfsense-authentication-api
- baseURL: https://pfsense.local/api/v2
  baseurl_source: declared
  description: Manage firewall aliases.
  name: pfSense Firewall Aliases API
  phrasing_intents:
  - id: listFirewallAliases
    intent: List firewall aliases
    question: Which IP addresses and networks are defined as firewall aliases?
  - id: getFirewallAlias
    intent: Get a firewall alias
    question: What addresses does a particular firewall alias contain?
  - id: createFirewallAlias
    intent: Create a firewall alias
    question: How do I add a new IP address alias for firewall rules?
  - id: patchFirewallAlias
    intent: Update a firewall alias
    question: Can I change the addresses in an existing firewall alias?
  - id: deleteFirewallAlias
    intent: Delete a firewall alias
    question: How do I remove an alias I no longer use?
  phrasing_ops: 5
  slug: pfsense-firewall-aliases-api
- baseURL: https://pfsense.local/api/v2
  baseurl_source: declared
  description: Apply pending firewall changes.
  name: pfSense Firewall Apply API
  phrasing_intents:
  - id: applyFirewall
    intent: Apply pending firewall changes
    question: How do I push pending firewall changes to the running configuration?
  phrasing_ops: 1
  slug: pfsense-firewall-apply-api
- baseURL: https://pfsense.local/api/v2
  baseurl_source: declared
  description: Manage firewall rules.
  name: pfSense Firewall Rules API
  phrasing_intents:
  - id: listFirewallRules
    intent: List firewall rules
    question: What firewall rules are configured on my pfSense firewall?
  - id: getFirewallRule
    intent: Get a firewall rule
    question: How do I view one firewall rule by its ID?
  - id: createFirewallRule
    intent: Create a firewall rule
    question: How do I add a new firewall rule to an interface?
  - id: patchFirewallRule
    intent: Update a firewall rule
    question: How do I change the source or destination of an existing rule?
  - id: deleteFirewallRule
    intent: Delete a firewall rule
    question: How do I remove a firewall rule I no longer need?
  phrasing_ops: 5
  slug: pfsense-firewall-rules-api
artifact_total: 16
collections:
- collection_type: open
  name: pfSense REST API (pfSense-pkg-RESTAPI) Authentication API
  slug: open-pfsense-authentication-api
- collection_type: open
  name: pfSense REST API (pfSense-pkg-RESTAPI) Authentication Firewall Aliases API
  slug: open-pfsense-firewall-aliases-api
- collection_type: open
  name: pfSense REST API (pfSense-pkg-RESTAPI) Authentication Firewall Apply API
  slug: open-pfsense-firewall-apply-api
- collection_type: open
  name: pfSense REST API (pfSense-pkg-RESTAPI) Authentication Firewall Rules API
  slug: open-pfsense-firewall-rules-api
- collection_type: open
  name: pfSense REST API (pfSense-pkg-RESTAPI)
  slug: open-pfsense
common:
- group: other
  href: https://artifacts.apis.io/pfsense/capabilities/pfsense-capability-edges.yml
  title: pfSense Business Capability Map
  type: CapabilityMap
  url: capabilities/pfsense-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/jaredhendrickson13/pfsense-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/jaredhendrickson13/pfsense-api/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/pfrest/pfSense-pkg-RESTAPI/blob/master/docs/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/jaredhendrickson13/pfsense-api/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/pfsense/agentic-access/pfsense-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pfsense-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pfsense/security/pfsense-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pfsense-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pfsense/security/pfsense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pfsense-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pfsense/authentication/pfsense-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pfsense-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.pfsense.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.netgate.com/pfsense/en/latest/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.netgate.com/pfsense-plus-software
- group: other
  title: ''
  type: Download
  url: https://www.pfsense.org/download/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pfsense
- group: other
  title: ''
  type: Vendor
  url: https://www.netgate.com/
- group: company
  title: ''
  type: Blog
  url: https://www.netgate.com/blog/rss.xml
created: '2026-05-11'
description: pfSense is an open-source firewall and router operating system based on FreeBSD, developed and maintained by Netgate, providing stateful firewall, routing, VPN (IPsec, OpenVPN, WireGuard), captive portal, traffic shaping, and IDS/IPS capabilities for home and enterprise networks. It is available as pfSense Community Edition (CE) and pfSense Plus, both managed via a web UI. The unofficial pfSense-pkg-RESTAPI package adds a REST and GraphQL API with 200+ endpoints under /api/v2 for automating firewall management, authenticated via local users, API keys, or JWT.
graphqls:
- description: Community-maintained REST and GraphQL API package for pfSense CE and pfSense Plus exposing 200+ endpoints under /api/v2 for firewall, interface, service, user, and system management. Authentication su
  name: pfSense GraphQL API
  slug: pfsense-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pfsense.png
layout: provider
modified: '2026-05-11'
name: pfSense
nav: Providers
network: true
overview: 'pfSense publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Firewall Aliases API, Firewall Apply API, and 2 more. Tagged areas include Firewall, Network Security, Router, VPN, and Open Source.


  The pfSense catalog on APIs.io includes 1 Spectral governance ruleset.


  pfSense''s developer surface includes authentication, documentation, pricing, engineering blog, and 12 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: pfSense API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: pfsense-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    - against: base
      contribution: 1.69
      facet: open_source
      score: 50.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.94
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 13.6
    contract_quality: 53.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 50.0
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pfsense/pfsense-2026-06-20T191628.png
security:
- kind: authentication
  name: pfSense Authentication
  slug: pfsense-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: pfSense Domain Security
  slug: pfsense-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: pfSense Vulnerability Disclosure
  slug: pfsense-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pfsense
tags:
- Firewall
- Network Security
- Router
- VPN
- Open Source
- FreeBSD
- Netgate
website: https://www.pfsense.org/
---
