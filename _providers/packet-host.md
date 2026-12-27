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
    cli: three_quarters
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
    operation_distinctiveness: mostly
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
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 97
  human_in_the_loop: 4
  name: Packet Host Agentic Access
  operation_count: 221
  slug: packet-host-agentic-access
  summary_line: 221 operations · 97 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Nearly all of the endpoints in the API require authentication. Authentication is performed by providing an authentication token (interchangeably referred to as an API key) in the `X-Auth-Token` HTTP r
  name: Packet Host Authentication API
  slug: packet-host-authentication-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Manage device batches. See project endpoints to list batches for a particular project. Check out the product docs to learn more about [Batch Deployment](https://metal.equinix.com/developers/docs/deplo
  name: Packet Host Batches API
  slug: packet-host-batches-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Manage BGP configs and sessions. See device endpoints to create and list BGP sessions for a particular device. Check out the product docs to learn more about [Local and Global BGP](https://metal.equin
  name: Packet Host BGP API
  slug: packet-host-bgp-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Capacity Management. Check out the product docs to learn more about [Capacity](https://metal.equinix.com/developers/docs/locations/capacity/).
  name: Packet Host Capacity API
  slug: packet-host-capacity-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: 'Console Log Details. Notice: This is a test feature currently under active development, and only available to certain users. Please contact Customer Success for more information.'
  name: Packet Host Console Log Details API
  slug: packet-host-console-log-details-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Device Management. Check out the product docs to learn more about [Server Devices](https://metal.equinix.com/developers/docs/servers/).
  name: Packet Host Devices API
  slug: packet-host-devices-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Email Management
  name: Packet Host Emails API
  slug: packet-host-emails-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Event Management
  name: Packet Host Events API
  slug: packet-host-events-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Facility Management. Check out the product docs to learn more about [Facilities](https://metal.equinix.com/developers/docs/locations/).
  name: Packet Host Facilities API
  slug: packet-host-facilities-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: 'Firmware Sets Management. Notice: Firmware Sets are a test feature currently under active development, and only available to certain users. Please contact Customer Success for more information.'
  name: Packet Host Firmware Sets API
  slug: packet-host-firmware-sets-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Hardware Reservation Management. Check out the product docs to learn more about [Reserved Hardware](https://metal.equinix.com/developers/docs/deploy/reserved/).
  name: Packet Host HardwareReservations API
  slug: packet-host-hardwarereservations-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Incident Management
  name: Packet Host Incidents API
  slug: packet-host-incidents-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Network Interconnections. See Instructions to create Network Interconnections at Check out the product docs to learn more about [Equinix Fabric](https://metal.equinix.com/developers/docs/networking/fa
  name: Packet Host Interconnections API
  slug: packet-host-interconnections-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Manage invitations. See project endpoints to create a new invitation. Check out the product docs to learn more about [Invitations](https://metal.equinix.com/developers/docs/accounts/).
  name: Packet Host Invitations API
  slug: packet-host-invitations-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: The Invoices API from Packet Host — 2 operation(s) for invoices.
  name: Packet Host Invoices API
  slug: packet-host-invoices-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Manage licenses. See project endpoints to list and create licenses for a particular project.
  name: Packet Host Licenses API
  slug: packet-host-licenses-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Membership Management (Project). Check out the product docs to learn more about [Membership](https://metal.equinix.com/developers/docs/accounts/).
  name: Packet Host Memberships API
  slug: packet-host-memberships-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Metal Gateway Management.Check out the product docs to learn more about [Metal Gateways](https://metal.equinix.com/developers/docs/networking/metal-gateway/).
  name: Packet Host MetalGateways API
  slug: packet-host-metalgateways-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Metro Management. Check out the product docs to learn more about [Metros](https://metal.equinix.com/developers/docs/locations/metros/).
  name: Packet Host Metros API
  slug: packet-host-metros-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Operating System Management. Check out the product docs to learn more about [Operating Systems choices](https://metal.equinix.com/developers/docs/operating-systems/).
  name: Packet Host OperatingSystems API
  slug: packet-host-operatingsystems-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Organizations Management. Check out the product docs to learn more about [Organizations](https://metal.equinix.com/developers/docs/accounts/).
  name: Packet Host Organizations API
  slug: packet-host-organizations-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Password Reset Token Management
  name: Packet Host PasswordResetTokens API
  slug: packet-host-passwordresettokens-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Plan Management (Device). Check out the product docs to learn more about [Device Plans](https://metal.equinix.com/developers/docs/servers/).
  name: Packet Host Plans API
  slug: packet-host-plans-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Port ManagementCheck out the product docs to learn more about [Port configurations](https://metal.equinix.com/developers/docs/layer2-networking/overview/).
  name: Packet Host Ports API
  slug: packet-host-ports-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Project Management. Check out the product docs to learn more about [Projects](https://metal.equinix.com/developers/docs/accounts/projects/).
  name: Packet Host Projects API
  slug: packet-host-projects-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Self Service Reservations
  name: Packet Host SelfServiceReservations API
  slug: packet-host-selfservicereservations-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Spot Market Pricing and Requests Management. Check out the product docs to learn more about [Spot Market features](https://metal.equinix.com/developers/docs/deploy/spot-market/).
  name: Packet Host SpotMarket API
  slug: packet-host-spotmarket-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Support request
  name: Packet Host SupportRequest API
  slug: packet-host-supportrequest-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Project Transfer Requests Management
  name: Packet Host TransferRequests API
  slug: packet-host-transferrequests-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Usage Management
  name: Packet Host Usages API
  slug: packet-host-usages-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: User Management
  name: Packet Host Users API
  slug: packet-host-users-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: User Verification Token Management
  name: Packet Host UserVerificationTokens API
  slug: packet-host-userverificationtokens-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Manage virtual networks (VLANs). See project endpoints to list and create virtual networks. Check out the product docs to learn more about [VLANs](https://metal.equinix.com/developers/docs/networking/
  name: Packet Host VLANs API
  slug: packet-host-vlans-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: VRF Management. A VRF is a project-scoped virtual router resource that defines a collection of customer-managed IP blocks that can be used in BGP peering on one or more virtual networks. Metal Gateway
  name: Packet Host VRFs API
  slug: packet-host-vrfs-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: OTP Management. Check out the product docs to learn more about [OTP](https://metal.equinix.com/developers/docs/accounts/two-factor-authentication/).
  name: Packet Host OT Ps API
  slug: packet-host-otps-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Manage IP addresses. See device and project endpoints to list and create IP assignments for a particular project or device. Check out the product docs to learn more about the basic networking features
  name: Packet Host IP Addresses API
  slug: packet-host-ip-addresses-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Payment Method Management
  name: Packet Host Payment Methods API
  slug: packet-host-payment-methods-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Manage SSH keys. See project endpoints to list and create project-level SSH keys.
  name: Packet Host SSH Keys API
  slug: packet-host-ssh-keys-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Two Factor Authentication Management. Check out the product docs to learn more about 2FA.
  name: Packet Host Two Factor Auth API
  slug: packet-host-two-factor-auth-api
- baseURL: https://api.equinix.com/metal/v1
  baseurl_source: declared
  description: Userdata Management
  name: Packet Host User Data API
  slug: packet-host-user-data-api
artifact_total: 86
collections:
- collection_type: open
  name: Metal Authentication API
  slug: open-packet-host-authentication-api
- collection_type: open
  name: Metal Authentication Batches API
  slug: open-packet-host-batches-api
- collection_type: open
  name: Metal Authentication BGP API
  slug: open-packet-host-bgp-api
- collection_type: open
  name: Metal Authentication Capacity API
  slug: open-packet-host-capacity-api
- collection_type: open
  name: Metal Authentication Console Log Details API
  slug: open-packet-host-console-log-details-api
- collection_type: open
  name: Metal Authentication Devices API
  slug: open-packet-host-devices-api
- collection_type: open
  name: Metal Authentication Emails API
  slug: open-packet-host-emails-api
- collection_type: open
  name: Metal Authentication Events API
  slug: open-packet-host-events-api
- collection_type: open
  name: Metal Authentication Facilities API
  slug: open-packet-host-facilities-api
- collection_type: open
  name: Metal Authentication Firmware Sets API
  slug: open-packet-host-firmware-sets-api
- collection_type: open
  name: Metal Authentication HardwareReservations API
  slug: open-packet-host-hardwarereservations-api
- collection_type: open
  name: Metal Authentication Incidents API
  slug: open-packet-host-incidents-api
- collection_type: open
  name: Metal Authentication Interconnections API
  slug: open-packet-host-interconnections-api
- collection_type: open
  name: Metal Authentication Invitations API
  slug: open-packet-host-invitations-api
- collection_type: open
  name: Metal Authentication Invoices API
  slug: open-packet-host-invoices-api
- collection_type: open
  name: Metal Authentication IPAddresses API
  slug: open-packet-host-ipaddresses-api
- collection_type: open
  name: Metal Authentication Licenses API
  slug: open-packet-host-licenses-api
- collection_type: open
  name: Metal Authentication Memberships API
  slug: open-packet-host-memberships-api
- collection_type: open
  name: Metal Authentication MetalGateways API
  slug: open-packet-host-metalgateways-api
- collection_type: open
  name: Metal Authentication Metros API
  slug: open-packet-host-metros-api
- collection_type: open
  name: Metal Authentication OperatingSystems API
  slug: open-packet-host-operatingsystems-api
- collection_type: open
  name: Metal Authentication Organizations API
  slug: open-packet-host-organizations-api
- collection_type: open
  name: Metal Authentication OTPs API
  slug: open-packet-host-otps-api
- collection_type: open
  name: Metal Authentication PasswordResetTokens API
  slug: open-packet-host-passwordresettokens-api
- collection_type: open
  name: Metal Authentication PaymentMethods API
  slug: open-packet-host-paymentmethods-api
- collection_type: open
  name: Metal Authentication Plans API
  slug: open-packet-host-plans-api
- collection_type: open
  name: Metal Authentication Ports API
  slug: open-packet-host-ports-api
- collection_type: open
  name: Metal Authentication Projects API
  slug: open-packet-host-projects-api
- collection_type: open
  name: Metal Authentication SelfServiceReservations API
  slug: open-packet-host-selfservicereservations-api
- collection_type: open
  name: Metal Authentication SpotMarket API
  slug: open-packet-host-spotmarket-api
- collection_type: open
  name: Metal Authentication SSHKeys API
  slug: open-packet-host-sshkeys-api
- collection_type: open
  name: Metal Authentication SupportRequest API
  slug: open-packet-host-supportrequest-api
- collection_type: open
  name: Metal Authentication TransferRequests API
  slug: open-packet-host-transferrequests-api
- collection_type: open
  name: Metal Authentication TwoFactorAuth API
  slug: open-packet-host-twofactorauth-api
- collection_type: open
  name: Metal Authentication Usages API
  slug: open-packet-host-usages-api
- collection_type: open
  name: Metal Authentication Userdata API
  slug: open-packet-host-userdata-api
- collection_type: open
  name: Metal Authentication Users API
  slug: open-packet-host-users-api
- collection_type: open
  name: Metal Authentication UserVerificationTokens API
  slug: open-packet-host-userverificationtokens-api
- collection_type: open
  name: Metal Authentication VLANs API
  slug: open-packet-host-vlans-api
- collection_type: open
  name: Metal Authentication VRFs API
  slug: open-packet-host-vrfs-api
common:
- group: other
  href: https://artifacts.apis.io/packet-host/capabilities/packet-host-capability-edges.yml
  title: Packet Host Business Capability Map
  type: CapabilityMap
  url: capabilities/packet-host-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://deploy.equinix.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.equinix.com/metal/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.equinix.com/api-catalog/metalv1/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/equinix
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.equinix.com/company/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.equinix.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.equinix.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.equinix.com/metal/
- group: auth
  href: https://artifacts.apis.io/packet-host/authentication/packet-host-authentication.yml
  title: ''
  type: Authentication
  url: authentication/packet-host-authentication.yml
- group: design
  href: https://artifacts.apis.io/packet-host/conventions/packet-host-conventions.yml
  title: ''
  type: Conventions
  url: conventions/packet-host-conventions.yml
- group: design
  href: https://artifacts.apis.io/packet-host/errors/packet-host-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/packet-host-problem-types.yml
- group: design
  href: https://artifacts.apis.io/packet-host/lifecycle/packet-host-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/packet-host-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/packet-host/data-model/packet-host-data-model.yml
  title: ''
  type: DataModel
  url: data-model/packet-host-data-model.yml
- group: design
  href: https://artifacts.apis.io/packet-host/conformance/packet-host-conformance.yml
  title: ''
  type: Conformance
  url: conformance/packet-host-conformance.yml
- group: build
  href: https://artifacts.apis.io/packet-host/packages/packet-host-packages.yml
  title: ''
  type: Packages
  url: packages/packet-host-packages.yml
- group: build
  href: https://artifacts.apis.io/packet-host/packages/packet-host-packages.yml
  title: ''
  type: SDKs
  url: packages/packet-host-packages.yml
- group: build
  href: https://artifacts.apis.io/packet-host/cli/packet-host-cli.yml
  title: ''
  type: CLI
  url: cli/packet-host-cli.yml
- group: agent
  href: https://artifacts.apis.io/packet-host/mcp/packet-host-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/packet-host-mcp.yml
- group: agent
  href: https://artifacts.apis.io/packet-host/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/packet-host/llms/packet-host-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/packet-host-llms.txt
- group: other
  href: https://artifacts.apis.io/packet-host/overlays/packet-host-metal-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/packet-host-metal-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/packet-host/agentic-access/packet-host-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/packet-host-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/packet-host/security/packet-host-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packet-host-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/packet-host/deprecation/packet-host-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/packet-host-deprecation-policy.yml
created: '2026-07-17'
description: 'Packet Host, Inc. (packet.com / api.packet.net) was a New York-based bare-metal cloud provider, backed by Battery Ventures, that let developers provision dedicated single-tenant servers on demand through a REST API, CLI, and Terraform. Equinix acquired Packet in 2020 and rebranded the service Equinix Metal, moving the API to api.equinix.com/metal/v1. Equinix Metal was fully retired: End-of-Sale was announced 2024-11-07 and the service was sunset 2026-06-30. This profile captures the Metal API surface (220 operations across 40 tags) and the Packet-to-Equinix-Metal lineage.'
image: https://raw.githubusercontent.com/packethost/metal-logo/main/Horizontal/Full%20Color/Equinix%20Metal%20Horizontal%20RGB.png
layout: provider
modified: '2026-07-20'
name: Packet Host
nav: Providers
network: true
overview: 'Packet Host publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 40 APIs, including Authentication API, Batches API, BGP API, and 37 more. Tagged areas include Company, Bare Metal, Cloud Infrastructure, Infrastructure-as-a-Service, and Servers.


  The Packet Host catalog on APIs.io includes 1 Spectral governance ruleset.


  Packet Host''s developer surface includes documentation, API reference, authentication, CLI, and 21 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Packet Host API Rules
  rule_count: 73
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 19
  slug: packet-host-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.77
  coverage:
    artifact_dirs: 25
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/packet-host/packet-host-2026-08-07T191242.png
security:
- kind: authentication
  name: Packet Host Authentication
  slug: packet-host-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Packet Host Domain Security
  slug: packet-host-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Manage a project and its SSH access
  slug: packet-host-manage-project-access
  url: https://artifacts.apis.io/packet-host/skills/packet-host-manage-project-access.md
- name: Provision a bare-metal device
  slug: packet-host-provision-device
  url: https://artifacts.apis.io/packet-host/skills/packet-host-provision-device.md
slug: packet-host
tags:
- Company
- Bare Metal
- Cloud Infrastructure
- Infrastructure-as-a-Service
- Servers
- Compute
- Provisioning
- Equinix Metal
- Retired
website: https://deploy.equinix.com/
---
