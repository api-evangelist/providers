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
  - '{''url'': ''https://www.cyberark.com/products/identity-management/'', ''status'': 301, ''note'': ''declared website redirects to https://www.paloaltonetworks.com/idira — a different registrable domain (cyberark.com -> paloaltonetworks.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    openapi_examples: partial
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
  score: 21.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: CyberArk Identity Agentic Access
  operation_count: 22
  slug: cyberark-identity-agentic-access
  summary_line: 22 operations · 16 acting
api_count: 1
apis:
- description: REST API for CyberArk Identity covering authentication, authorization, OAuth 2.0 token endpoints, user and role management, directory services, application provisioning, and policy operations. Support
  name: CyberArk Identity API
  slug: identity-api
- baseURL: https://<tenant>.id.cyberark.cloud
  baseurl_source: declared
  description: The Authentication API from CyberArk Identity — 3 operation(s) for authentication.
  name: CyberArk Identity Authentication API
  slug: cyberark-identity-authentication-api
- baseURL: https://<tenant>.id.cyberark.cloud
  baseurl_source: declared
  description: The CDirectoryService API from CyberArk Identity — 3 operation(s) for cdirectoryservice.
  name: CyberArk Identity CDirectoryService API
  slug: cyberark-identity-cdirectoryservice-api
- baseURL: https://<tenant>.id.cyberark.cloud
  baseurl_source: declared
  description: The ExtData API from CyberArk Identity — 1 operation(s) for extdata.
  name: CyberArk Identity ExtData API
  slug: cyberark-identity-extdata-api
- baseURL: https://<tenant>.id.cyberark.cloud
  baseurl_source: declared
  description: The Org API from CyberArk Identity — 2 operation(s) for org.
  name: CyberArk Identity Org API
  slug: cyberark-identity-org-api
- baseURL: https://<tenant>.id.cyberark.cloud
  baseurl_source: declared
  description: The SCIM API from CyberArk Identity — 4 operation(s) for scim.
  name: CyberArk Identity SCIM API
  slug: cyberark-identity-scim-api
- baseURL: https://<tenant>.id.cyberark.cloud
  baseurl_source: declared
  description: The UserMgmt API from CyberArk Identity — 5 operation(s) for usermgmt.
  name: CyberArk Identity UserMgmt API
  slug: cyberark-identity-usermgmt-api
- baseURL: https://<tenant>.id.cyberark.cloud
  baseurl_source: declared
  description: The OAuth API from CyberArk Identity — 1 operation(s) for oauth.
  name: CyberArk Identity O Auth API
  slug: cyberark-identity-oauth-api
artifact_total: 21
collections:
- collection_type: open
  name: CyberArk Identity REST Authentication API
  slug: open-cyberark-identity-authentication-api
- collection_type: open
  name: CyberArk Identity REST Authentication CDirectoryService API
  slug: open-cyberark-identity-cdirectoryservice-api
- collection_type: open
  name: CyberArk Identity REST Authentication ExtData API
  slug: open-cyberark-identity-extdata-api
- collection_type: open
  name: CyberArk Identity REST Authentication OAuth API
  slug: open-cyberark-identity-oauth-api
- collection_type: open
  name: CyberArk Identity REST Authentication Org API
  slug: open-cyberark-identity-org-api
- collection_type: open
  name: CyberArk Identity REST Authentication SCIM API
  slug: open-cyberark-identity-scim-api
- collection_type: open
  name: CyberArk Identity REST Authentication UserMgmt API
  slug: open-cyberark-identity-usermgmt-api
- collection_type: open
  name: CyberArk Identity REST API
  slug: open-cyberark-identity
common:
- group: other
  href: https://artifacts.apis.io/cyberark-identity/capabilities/cyberark-identity-capability-edges.yml
  title: CyberArk Identity Business Capability Map
  type: CapabilityMap
  url: capabilities/cyberark-identity-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cyberark-identity/agentic-access/cyberark-identity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cyberark-identity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cyberark-identity/security/cyberark-identity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cyberark-identity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cyberark-identity/security/cyberark-identity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyberark-identity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cyberark-identity/authentication/cyberark-identity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cyberark-identity-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.cyberark.com/products/identity-management/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cyberark.com/identity/latest/en/
- group: docs
  title: ''
  type: API Docs
  url: https://api-docs-identity.cyberark.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cyberark.com/contact-us/
- group: start
  title: ''
  type: Signup
  url: https://www.cyberark.com/try-buy/
- group: company
  title: ''
  type: Blog
  url: https://www.cyberark.com/feed/
created: '2026-05-11'
description: CyberArk Identity is a SaaS identity and access management platform offering single sign-on (SSO), multi-factor authentication (MFA), adaptive access, lifecycle management, directory services, and privileged access controls for workforce and customer identities. The platform integrates with thousands of applications and supports enterprise zero-trust strategies. CyberArk Identity exposes REST APIs for authentication, authorization, user and role management, and policy operations, authenticated via OAuth 2.0 (including client_credentials) or session tokens obtained via /Security/StartAuthentication and /Security/AdvanceAuthentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cyberark-identity.png
layout: provider
modified: '2026-05-11'
name: CyberArk Identity
nav: Providers
network: true
overview: 'CyberArk Identity publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, CDirectoryService API, ExtData API, and 5 more. Tagged areas include Identity, Identity and Access Management, SSO, Multi-Factor Authentication, and OAuth.


  The CyberArk Identity catalog on APIs.io includes 1 Spectral governance ruleset.


  CyberArk Identity''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 6 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: CyberArk Identity API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 2
  slug: cyberark-identity-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 53.4
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 27.0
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
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cyberark-identity/cyberark-identity-2026-06-20T175406.png
security:
- kind: authentication
  name: CyberArk Identity Authentication
  slug: cyberark-identity-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: CyberArk Identity Domain Security
  slug: cyberark-identity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: CyberArk Identity Trust Center
  slug: cyberark-identity-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
slug: cyberark-identity
tags:
- Identity
- Identity and Access Management
- SSO
- Multi-Factor Authentication
- OAuth
- Zero Trust
- Authentication
website: https://www.cyberark.com/products/identity-management/
---
