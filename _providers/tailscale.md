---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Tailscale Agentic Access
  operation_count: 47
  slug: tailscale-agentic-access
  summary_line: 47 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.tailscale.com/api/v2
  baseurl_source: declared
  description: The Devices API from Tailscale — 12 operation(s) for devices.
  name: Tailscale Devices API
  phrasing_intents:
  - id: listTailnetDevices
    intent: List devices in a tailnet
    question: Which devices are connected to my tailnet?
  - id: listTailnetDeviceAttributes
    intent: List device attributes in a tailnet
    question: What attributes are set on devices in my tailnet?
  - id: getDevice
    intent: Get a device
    question: What details are stored for one device?
  - id: deleteDevice
    intent: Delete a device
    question: How do I remove a device from my tailnet?
  - id: expireDevice
    intent: Expire a device's key
    question: How do I revoke a device's key without deleting it?
  - id: getDeviceRoutes
    intent: Get a device's routes
    question: Which routes does a specific device advertise?
  - id: setDeviceRoutes
    intent: Set a device's routes
    question: How do I change which routes a device advertises?
  - id: authorizeDevice
    intent: Authorize a device
    question: How do I approve a device that is waiting for authorization?
  phrasing_ops: 15
  slug: tailscale-devices-api
- baseURL: https://api.tailscale.com/api/v2
  baseurl_source: declared
  description: The DNS API from Tailscale — 3 operation(s) for dns.
  name: Tailscale DNS API
  phrasing_intents:
  - id: getDnsNameservers
    intent: Get a tailnet's DNS nameservers
    question: Which DNS nameservers are configured for my tailnet?
  - id: setDnsNameservers
    intent: Set a tailnet's DNS nameservers
    question: How do I change which upstream DNS servers my tailnet uses?
  - id: getDnsPreferences
    intent: Get a tailnet's DNS preferences
    question: What DNS preferences are set for my tailnet?
  - id: setDnsPreferences
    intent: Set a tailnet's DNS preferences
    question: How do I change the DNS preferences for my tailnet?
  - id: getDnsSearchPaths
    intent: Get a tailnet's DNS search paths
    question: What DNS search paths are configured for my tailnet?
  - id: setDnsSearchPaths
    intent: Set a tailnet's DNS search paths
    question: How do I change the DNS search paths for my tailnet?
  phrasing_ops: 6
  slug: tailscale-dns-api
- baseURL: https://api.tailscale.com/api/v2
  baseurl_source: declared
  description: The Invites API from Tailscale — 7 operation(s) for invites.
  name: Tailscale Invites API
  phrasing_intents:
  - id: listDeviceInvitesForDevice
    intent: List invites sent to a device
    question: Which invites have been sent to a particular device?
  - id: createDeviceInvite
    intent: Invite a device to a node
    question: How do I invite a new device to a node?
  - id: listUserInvites
    intent: List user invites for a tailnet
    question: Who has been invited to my tailnet?
  - id: createUserInvite
    intent: Invite a user to a tailnet
    question: How do I invite a person to join my tailnet?
  - id: getUserInvite
    intent: Get a user invite
    question: What are the details of a specific user invite?
  - id: deleteUserInvite
    intent: Revoke a user invite
    question: How do I cancel a user invite I sent?
  - id: resendUserInvite
    intent: Resend a user invite
    question: How do I resend an invitation to someone who never accepted?
  - id: getDeviceInvite
    intent: Get a device invite
    question: What are the details of a specific device invite?
  phrasing_ops: 11
  slug: tailscale-invites-api
- baseURL: https://api.tailscale.com/api/v2
  baseurl_source: declared
  description: The Keys API from Tailscale — 2 operation(s) for keys.
  name: Tailscale Keys API
  phrasing_intents:
  - id: listKeys
    intent: List API keys
    question: Which API keys exist for my tailnet?
  - id: createKey
    intent: Create an API key
    question: How do I generate a new API key for my tailnet?
  - id: getKey
    intent: Get an API key
    question: What are the details of a specific API key?
  - id: deleteKey
    intent: Revoke an API key
    question: How do I revoke an API key I no longer trust?
  phrasing_ops: 4
  slug: tailscale-keys-api
- baseURL: https://api.tailscale.com/api/v2
  baseurl_source: declared
  description: The Logging API from Tailscale — 4 operation(s) for logging.
  name: Tailscale Logging API
  phrasing_intents:
  - id: getConfigurationLog
    intent: Get a tailnet's configuration audit log
    question: Who changed the ACL policy on my tailnet recently?
  - id: getNetworkLog
    intent: Get a tailnet's network flow logs
    question: What network traffic is flowing through my tailnet?
  - id: getLogStream
    intent: Get a log stream's configuration
    question: Is a log stream for a tailnet enabled?
  - id: setLogStream
    intent: Enable or configure a log stream
    question: How do I turn on flow logs for a tailnet?
  - id: deleteLogStream
    intent: Delete a log stream configuration
    question: How do I stop sending a log stream to a destination?
  - id: getLogStreamStatus
    intent: Get a log stream's status
    question: Is my log stream actually sending logs?
  phrasing_ops: 6
  slug: tailscale-logging-api
- baseURL: https://api.tailscale.com/api/v2
  baseurl_source: declared
  description: The Policy API from Tailscale — 2 operation(s) for policy.
  name: Tailscale Policy API
  phrasing_intents:
  - id: getAclPolicy
    intent: Get a tailnet's ACL policy
    question: What access control policy is applied to my tailnet?
  - id: setAclPolicy
    intent: Set a tailnet's ACL policy
    question: How do I change the access control policy on a tailnet?
  - id: validateAclPolicy
    intent: Validate an ACL policy file
    question: Is my ACL policy file valid before I apply it?
  phrasing_ops: 3
  slug: tailscale-policy-api
- baseURL: https://api.tailscale.com/api/v2
  baseurl_source: declared
  description: The Tailnet API from Tailscale — 2 operation(s) for tailnet.
  name: Tailscale Tailnet API
  phrasing_intents:
  - id: listTailnetDevices
    intent: List devices in a tailnet
    question: Which devices are connected to my tailnet?
  - id: listTailnetDeviceAttributes
    intent: List device attributes in a tailnet
    question: What attributes are set on each device in a tailnet?
  phrasing_ops: 2
  slug: tailscale-tailnet-api
artifact_total: 25
collections:
- collection_type: open
  name: Tailscale REST Devices API
  slug: open-tailscale-devices-api
- collection_type: open
  name: Tailscale REST Devices DNS API
  slug: open-tailscale-dns-api
- collection_type: open
  name: Tailscale REST Devices Invites API
  slug: open-tailscale-invites-api
- collection_type: open
  name: Tailscale REST Devices Keys API
  slug: open-tailscale-keys-api
- collection_type: open
  name: Tailscale REST Devices Logging API
  slug: open-tailscale-logging-api
- collection_type: open
  name: Tailscale REST Devices Policy API
  slug: open-tailscale-policy-api
- collection_type: open
  name: Tailscale REST Devices Tailnet API
  slug: open-tailscale-tailnet-api
- collection_type: open
  name: Tailscale REST API
  slug: open-tailscale
common:
- group: operate
  href: https://artifacts.apis.io/tailscale/rate-limits/tailscale-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tailscale-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tailscale/plans/tailscale-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tailscale-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tailscale/capabilities/tailscale-capability-edges.yml
  title: Tailscale Business Capability Map
  type: CapabilityMap
  url: capabilities/tailscale-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tailscale/agentic-access/tailscale-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tailscale-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tailscale/security/tailscale-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tailscale-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tailscale/security/tailscale-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tailscale-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tailscale/security/tailscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tailscale-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tailscale/authentication/tailscale-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tailscale-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tailscale
- group: company
  title: ''
  type: Website
  url: https://tailscale.com
- group: docs
  title: ''
  type: Documentation
  url: https://tailscale.com/kb/
- group: commercial
  title: ''
  type: Pricing
  url: https://tailscale.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://login.tailscale.com/start
- group: build
  title: ''
  type: GitHub
  url: https://github.com/tailscale/tailscale
- group: company
  title: ''
  type: Blog
  url: https://tailscale.com/blog/index.xml
- group: other
  href: https://artifacts.apis.io/tailscale/compliance/tailscale-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tailscale-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tailscale/tailscale-skill
created: '2026-05-11'
description: Tailscale is a zero-config mesh VPN built on WireGuard that creates secure private networks between devices, users, and services with identity-based access controls, Access Control Lists (ACLs), DNS, and device sharing. Tailscale eliminates traditional VPN complexity with peer-to-peer connectivity and SSO-based authentication. The Tailscale REST API provides programmatic control over tailnets, devices, users, ACLs, and keys using API tokens or OAuth client credentials.
finops:
- has_sources: true
  method: derived
  name: Tailscale Finops
  primary_unit: user
  service_category: ''
  slug: tailscale-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tailscale.png
layout: provider
modified: '2026-05-11'
name: Tailscale
nav: Providers
network: true
overview: 'Tailscale publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Devices API, DNS API, Invites API, and 4 more. Tagged areas include VPN, Mesh Networking, Wire Guard, Zero Trust, and Networking.


  The Tailscale catalog on APIs.io includes 1 Spectral governance ruleset.


  Tailscale''s developer surface includes authentication, documentation, pricing, signup flow, GitHub presence, engineering blog, and 11 more developer resources.'
plans:
- name: Tailscale Plans Pricing
  plan_count: 6
  slug: tailscale-plans-pricing
- name: Tailscale Price Estimates
  plan_count: 0
  slug: tailscale-price-estimates
random_paper: 26
rate_limits:
- limit_count: 1
  name: Tailscale Rate Limits
  slug: tailscale-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Tailscale API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: tailscale-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 29.5
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tailscale/tailscale-2026-06-20T194858.png
security:
- kind: authentication
  name: Tailscale Authentication
  slug: tailscale-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Tailscale Domain Security
  slug: tailscale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tailscale Vulnerability Disclosure
  slug: tailscale-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Tailscale Trust Center
  slug: tailscale-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
slug: tailscale
tags:
- VPN
- Mesh Networking
- Wire Guard
- Zero Trust
- Networking
- Identity
website: https://tailscale.com
---
