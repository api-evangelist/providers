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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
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
- acting_count: 21
  human_in_the_loop: 2
  name: HorizonIQ Agentic Access
  operation_count: 54
  slug: horizoniq-agentic-access
  summary_line: 54 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: Endpoints related to Action Items
  name: HorizonIQ Action Items API
  phrasing_intents:
  - id: getActionItemsByActionItemUUID
    intent: Get one action item
    question: Can I look up a single action item by its UUID?
  - id: getActionItems
    intent: List grouped action items
    question: What action items does the system have, grouped by category?
  - id: updateActionItemsAcknowledgment
    intent: Acknowledge action items
    question: How do I acknowledge action items I've seen?
  phrasing_ops: 3
  slug: horizoniq-action-items-api
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: Endpoints related to Billing
  name: HorizonIQ Billing API
  phrasing_intents:
  - id: getBillingCredits
    intent: List billing credits
    question: What billing credits do I have?
  - id: getBillingInvoicesByInvoiceUUIDCsv
    intent: Download an invoice as CSV
    question: Can I download an invoice as a CSV file?
  - id: getBillingInvoicesByInvoiceUUIDPdf
    intent: Download an invoice as PDF
    question: Can I download an invoice as a PDF?
  - id: getBillingInvoicesByInvoiceUUID
    intent: Get one invoice
    question: What are the details of a specific invoice?
  - id: getBillingInvoices
    intent: List invoices
    question: Which invoices have I been billed for?
  - id: getBillingServicesActive
    intent: List active billable services
    question: Which services am I still being charged for?
  - id: getBillingServicesCancelled
    intent: List cancelled billable services
    question: Which services did I cancel billing on?
  phrasing_ops: 7
  slug: horizoniq-billing-api
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: Endpoints related to devices
  name: HorizonIQ Devices API
  phrasing_intents:
  - id: getDevicesByDeviceUUID
    intent: Get a device by UUID
    question: How do I look up one device's details by its UUID?
  - id: getDevices
    intent: List devices
    question: Which devices are in my Compass account?
  phrasing_ops: 2
  slug: horizoniq-devices-api
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: Endpoints related to images
  name: HorizonIQ Images API
  phrasing_intents:
  - id: getImages
    intent: List OS images in the catalog
    question: Which public and private operating system images are in my Compass catalog?
  - id: createImages
    intent: Upload an OS image to the catalog
    question: How do I upload a custom operating system image for server installs?
  phrasing_ops: 2
  slug: horizoniq-images-api
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: Endpoints related to managed firewalls
  name: HorizonIQ Managed Firewalls API
  phrasing_intents:
  - id: getFirewallsByFirewallUUID
    intent: Get one managed firewall
    question: What are the settings of a specific managed firewall?
  - id: getFirewalls
    intent: List managed firewalls
    question: Which managed firewalls do we have in inventory?
  phrasing_ops: 2
  slug: horizoniq-managed-firewalls-api
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: Endpoints related to Servers
  name: HorizonIQ Servers API
  phrasing_intents:
  - id: getServersByServerUUIDActionItemsInactive
    intent: List inactive action items on a server
    question: Which action items on my server are still inactive?
  - id: getServersByServerUUIDActionItems
    intent: List all action items on a server
    question: What action items does a server have, active and inactive?
  - id: getServersByServerUUIDImages
    intent: List images available for a server reinstall
    question: Which OS images can I reinstall a server onto?
  - id: getServersByServerUUIDInstallProgress
    intent: Check a server's install progress
    question: How far along is the OS install on my server?
  - id: getServersByServerUUIDNetworks
    intent: Get a server's public and private networks
    question: Which public and private networks is my server on?
  - id: getServersByServerUUIDRdns
    intent: Get a server's reverse DNS
    question: What reverse DNS records are set on my server?
  - id: getServersByServerUUIDRootPassword
    intent: Get a server's root password
    question: What is the root password for my server?
  - id: updateServersByServerUUIDRootPassword
    intent: Update the portal's root password for a server
    question: How do I sync the portal's root password with what's actually on the server?
  phrasing_ops: 14
  slug: horizoniq-servers-api
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: The SSL Certificates API from HorizonIQ — 5 operation(s) for ssl certificates.
  name: HorizonIQ SSL Certificates API
  phrasing_intents:
  - id: getSslCertificatesByCertificateId
    intent: Get an SSL certificate
    question: How do I look up one SSL certificate by its ID?
  - id: getSslCertificates
    intent: List SSL certificates
    question: Which SSL certificates do I have on file?
  - id: createSslCertificatesByCertificateIdFinalize
    intent: Finalize an SSL certificate
    question: How do I finalize an SSL certificate after I get the CSR?
  - id: createSslCertificatesByCertificateIdResendApproval
    intent: Resend an SSL certificate approval
    question: Can I resend the approval email for an SSL certificate?
  - id: createSslCertificatesInitialize
    intent: Request a new SSL certificate
    question: How do I request a new SSL certificate for a hostname?
  phrasing_ops: 5
  slug: horizoniq-ssl-certificates-api
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: Endpoints related to support cases
  name: HorizonIQ Support API
  phrasing_intents:
  - id: getSupportCasesByCaseIdAttachmentsByAttachmentId
    intent: Download a support case attachment
    question: How do I download a file that was attached to a support case?
  - id: getSupportCasesByCaseIdAttachments
    intent: List attachments on a support case
    question: Which files have been attached to a support case?
  - id: createSupportCasesByCaseIdAttachments
    intent: Upload files to a support case
    question: How do I attach files to an existing support case?
  - id: getSupportCasesByCaseIdComments
    intent: List comments on a support case
    question: What has been said in the comments of a support case?
  - id: createSupportCasesByCaseIdComments
    intent: Comment on a support case
    question: How do I add a comment to a support case?
  - id: getSupportCasesByCaseId
    intent: Get a support case
    question: What is the status of a particular support case?
  - id: updateSupportCasesByCaseId
    intent: Change a support case's state
    question: How do I put a support case on hold or reopen it?
  - id: getSupportCases
    intent: List support cases
    question: Which support cases are open or in progress?
  phrasing_ops: 9
  slug: horizoniq-support-api
- baseURL: https://api.compass.horizoniq.com/v1
  baseurl_source: declared
  description: Enpionts related to user accounts
  name: HorizonIQ User Accounts API
  phrasing_intents:
  - id: deleteUsersByUserUUID
    intent: Delete a user account
    question: How do I remove a user account from Compass?
  - id: getUsersByUserUUID
    intent: Get a user account
    question: How do I look up one user's account details by UUID?
  - id: updateUsersByUserUUID
    intent: Update a user account
    question: How do I change a user's phone number or department?
  - id: getUsersRoles
    intent: List user roles
    question: What roles can I assign to users?
  - id: getUsers
    intent: List user accounts
    question: Who are the users in my Compass account?
  - id: createUsers
    intent: Add a user account
    question: How do I add a new user to Compass?
  - id: updateUsersByUserUUIDAdminDisabled
    intent: Remove admin permissions from a user
    question: How do I take away administrator permissions from a user?
  - id: updateUsersByUserUUIDAdminEnabled
    intent: Give a user admin permissions
    question: How do I make a user an administrator?
  phrasing_ops: 10
  slug: horizoniq-user-accounts-api
artifact_total: 29
collections:
- collection_type: open
  name: Compass Action Items API
  slug: open-horizoniq-action-items-api
- collection_type: open
  name: Compass Action Items Billing API
  slug: open-horizoniq-billing-api
- collection_type: open
  name: Compass Action Items Devices API
  slug: open-horizoniq-devices-api
- collection_type: open
  name: Compass Action Items Images API
  slug: open-horizoniq-images-api
- collection_type: open
  name: Compass Action Items Managed Firewalls API
  slug: open-horizoniq-managed-firewalls-api
- collection_type: open
  name: Compass Action Items Servers API
  slug: open-horizoniq-servers-api
- collection_type: open
  name: Compass Action Items SSL Certificates API
  slug: open-horizoniq-ssl-certificates-api
- collection_type: open
  name: Compass Action Items Support API
  slug: open-horizoniq-support-api
- collection_type: open
  name: Compass Action Items User Accounts API
  slug: open-horizoniq-user-accounts-api
common:
- group: commercial
  href: https://artifacts.apis.io/horizoniq/plans/horizoniq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/horizoniq-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.horizoniq.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/horizoniq/capabilities/horizoniq-capability-edges.yml
  title: HorizonIQ Business Capability Map
  type: CapabilityMap
  url: capabilities/horizoniq-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://compass-horizoniq.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://compass-horizoniq.readme.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://compass-horizoniq.readme.io/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://compass-horizoniq.readme.io/reference/general-api-information
- group: auth
  href: https://artifacts.apis.io/horizoniq/authentication/horizoniq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/horizoniq-authentication.yml
- group: docs
  href: https://artifacts.apis.io/horizoniq/openapi/_original/horizoniq-compass-openapi-original.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/horizoniq-compass-openapi-original.yml
- group: other
  href: https://artifacts.apis.io/horizoniq/overlays/horizoniq-compass-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/horizoniq-compass-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/horizoniq/mcp/horizoniq-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/horizoniq-mcp.yml
- group: agent
  href: https://artifacts.apis.io/horizoniq/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/horizoniq/llms/horizoniq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/horizoniq-llms.txt
- group: design
  href: https://artifacts.apis.io/horizoniq/conventions/horizoniq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/horizoniq-conventions.yml
- group: design
  href: https://artifacts.apis.io/horizoniq/data-model/horizoniq-data-model.yml
  title: ''
  type: DataModel
  url: data-model/horizoniq-data-model.yml
- group: design
  href: https://artifacts.apis.io/horizoniq/errors/horizoniq-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/horizoniq-problem-types.yml
- group: design
  href: https://artifacts.apis.io/horizoniq/conformance/horizoniq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/horizoniq-conformance.yml
- group: design
  href: https://artifacts.apis.io/horizoniq/lifecycle/horizoniq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/horizoniq-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/horizoniq/agentic-access/horizoniq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/horizoniq-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/horizoniq/well-known/horizoniq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/horizoniq-well-known.yml
- group: auth
  href: https://artifacts.apis.io/horizoniq/security/horizoniq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/horizoniq-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.horizoniq.com/compliance/
- group: auth
  href: https://artifacts.apis.io/horizoniq/security/horizoniq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/horizoniq-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.horizoniq.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.horizoniq.com/contact-us/
- group: commercial
  title: ''
  type: Pricing
  url: https://shop.horizoniq.com/
- group: start
  title: ''
  type: SignUp
  url: https://horizoniq.com/free-trial
- group: start
  title: ''
  type: Login
  url: https://compass.horizoniq.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.horizoniq.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.horizoniq.com/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.horizoniq.com/
- group: other
  href: https://artifacts.apis.io/horizoniq/privacy/horizoniq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/horizoniq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/horizoniq/compliance/horizoniq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/horizoniq-compliance.yml
created: '2026-07-17'
description: HorizonIQ (formerly INAP / Internap) is a US infrastructure provider delivering fully managed private cloud, bare metal servers, and GPU dedicated servers, along with block and object storage, backup and recovery, connectivity, load balancing, firewalls, and DDoS mitigation across its data center footprint. Its Compass platform gives customers self-service provisioning, monitoring, and automation, exposed programmatically through the Compass REST API for managing servers, devices, managed firewalls, OS images, SSL certificates, billing, users, action items, and support cases. HorizonIQ holds SOC 2 Type II, ISO 27001, and PCI DSS certifications.
finops:
- has_sources: true
  method: derived
  name: HorizonIQ Finops
  primary_unit: server
  service_category: ''
  slug: horizoniq-finops
  template: false
image: https://www.horizoniq.com/wp-content/uploads/2024/01/HorizonIQ_FullColor_Horizontal.png
layout: provider
modified: '2026-10-06'
name: HorizonIQ
nav: Providers
network: true
overview: 'HorizonIQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Action Items API, Billing API, Devices API, and 6 more. Tagged areas include Company, Enterprise, Cloud, Bare Metal, and Infrastructure.


  The HorizonIQ catalog on APIs.io includes 1 Spectral governance ruleset.


  HorizonIQ''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, pricing, and 26 more developer resources.'
plans:
- name: HorizonIQ Plans Pricing
  plan_count: 9
  slug: horizoniq-plans-pricing
- name: HorizonIQ Price Estimates
  plan_count: 0
  slug: horizoniq-price-estimates
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: HorizonIQ API Rules
  rule_count: 57
  severity_counts:
    error: 49
    hint: 0
    info: 3
    warn: 5
  slug: horizoniq-rules
score:
  band: developing
  composite: 53.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.42
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 53.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/horizoniq/horizoniq-2026-07-25T221431.png
security:
- kind: authentication
  name: HorizonIQ Authentication
  slug: horizoniq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HorizonIQ Domain Security
  slug: horizoniq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HorizonIQ Trust Center
  slug: horizoniq-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 3
skills:
- name: Manage HorizonIQ Compass team access
  slug: horizoniq-manage-team-access
  url: https://artifacts.apis.io/horizoniq/skills/horizoniq-manage-team-access.md
- name: Provision a HorizonIQ SSL certificate
  slug: horizoniq-provision-ssl-certificate
  url: https://artifacts.apis.io/horizoniq/skills/horizoniq-provision-ssl-certificate.md
- name: Reinstall a HorizonIQ bare metal server
  slug: horizoniq-reinstall-server
  url: https://artifacts.apis.io/horizoniq/skills/horizoniq-reinstall-server.md
slug: horizoniq
tags:
- Company
- Enterprise
- Cloud
- Bare Metal
- Infrastructure
- Private Cloud
- Hosting
- Data Center
- Compute
- Storage
website: https://www.horizoniq.com/
---
