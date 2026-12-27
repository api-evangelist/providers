---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Brocade Agentic Access
  operation_count: 15
  slug: brocade-agentic-access
  summary_line: 15 operations · 8 acting
api_count: 1
apis:
- description: The Brocade Fabric OS REST API provides a programmable web-service interface for managing Brocade SAN switches across a fabric. It supports YANG-based modules for configuring and monitoring switch res
  name: Brocade Fabric OS REST API
  slug: brocade-fabric-os-rest-api
- description: 'The Brocade SANnav Management Portal REST API provides a programmable web-service interface for accessing and managing the SANnav Management Portal server. REST API services include Login, Discovery, '
  name: Brocade SANnav Management Portal REST API
  slug: brocade-sannav-management-portal-rest-api
- description: The Brocade SANnav Northbound Streaming API enables real-time streaming of SAN telemetry and event data from the SANnav Management Portal to external systems. It provides northbound streaming of fault
  name: Brocade SANnav Northbound Streaming API
  slug: brocade-sannav-northbound-streaming-api
- description: The Brocade Network Advisor REST API provided a web-services interface for configuring and monitoring Brocade SAN switches, including fabric management, topology, zoning, and performance data retrieva
  name: Brocade Network Advisor REST API
  slug: brocade-network-advisor-rest-api
- description: 'The Brocade Workflow Composer was a network automation platform based on StackStorm for event-driven automation and orchestration workflows. The product was transferred to Extreme Networks as part of '
  name: Brocade Workflow Composer API
  slug: brocade-workflow-composer-api
- description: 'The Brocade VCS Fabric API provided REST interfaces for Virtual Cluster Switching fabric configuration on Brocade VDX switches. The VCS Fabric product line was transferred to Extreme Networks as part '
  name: Brocade VCS Fabric API
  slug: brocade-vcs-fabric-api
- baseURL: https://{switch-ip}/rest
  baseurl_source: declared
  description: The Chassis API from Brocade — 1 operation(s) for chassis.
  name: Brocade Chassis API
  slug: brocade-chassis-api
- baseURL: https://{switch-ip}/rest
  baseurl_source: declared
  description: The Interfaces API from Brocade — 2 operation(s) for interfaces.
  name: Brocade Interfaces API
  slug: brocade-interfaces-api
- baseURL: https://{switch-ip}/rest
  baseurl_source: declared
  description: The Operations API from Brocade — 4 operation(s) for operations.
  name: Brocade Operations API
  slug: brocade-operations-api
- baseURL: https://{switch-ip}/rest
  baseurl_source: declared
  description: The Session API from Brocade — 2 operation(s) for session.
  name: Brocade Session API
  slug: brocade-session-api
- baseURL: https://{switch-ip}/rest
  baseurl_source: declared
  description: The Switch API from Brocade — 1 operation(s) for switch.
  name: Brocade Switch API
  slug: brocade-switch-api
- baseURL: https://{switch-ip}/rest
  baseurl_source: declared
  description: The Zoning API from Brocade — 2 operation(s) for zoning.
  name: Brocade Zoning API
  slug: brocade-zoning-api
artifact_total: 26
collections:
- collection_type: open
  name: Brocade Fabric OS REST Chassis API
  slug: open-brocade-chassis-api
- collection_type: open
  name: Brocade Fabric OS REST Chassis Interfaces API
  slug: open-brocade-interfaces-api
- collection_type: open
  name: Brocade Fabric OS REST Chassis Operations API
  slug: open-brocade-operations-api
- collection_type: open
  name: Brocade Fabric OS REST Chassis Session API
  slug: open-brocade-session-api
- collection_type: open
  name: Brocade Fabric OS REST Chassis Switch API
  slug: open-brocade-switch-api
- collection_type: open
  name: Brocade Fabric OS REST Chassis Zoning API
  slug: open-brocade-zoning-api
- collection_type: open
  name: Brocade Fabric OS REST API
  slug: open-brocade
common:
- group: auth
  title: ''
  type: Security
  url: https://www.broadcom.com/products/mainframe/security
- group: other
  title: ''
  type: Leadership
  url: https://www.broadcom.com/products/cybersecurity/endpoint/management/it-management-suite
- group: design
  href: https://artifacts.apis.io/brocade/rules/brocade-rules.yml
  title: ''
  type: Spectral
  url: rules/brocade-rules.yml
- group: design
  href: https://artifacts.apis.io/brocade/vocabulary/brocade-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/brocade-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/brocade/conformance/brocade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brocade-conformance.yml
- group: other
  href: https://artifacts.apis.io/brocade/hosts/brocade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brocade-hosts.yml
- group: build
  href: https://artifacts.apis.io/brocade/integrations/brocade-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/brocade-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/brocade/vendors/brocade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brocade-vendors.yml
- group: build
  href: https://artifacts.apis.io/brocade/packages/brocade-packages.yml
  title: ''
  type: Packages
  url: packages/brocade-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.broadcom.com/
- group: commercial
  href: https://artifacts.apis.io/brocade/plans/brocade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brocade-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brocade/rate-limits/brocade-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brocade-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brocade/finops/brocade-finops.yml
  title: ''
  type: FinOps
  url: finops/brocade-finops.yml
- group: other
  href: https://artifacts.apis.io/brocade/overlays/brocade-communications-systems-chassis-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brocade-communications-systems-chassis-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brocade/overlays/brocade-communications-systems-interfaces-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brocade-communications-systems-interfaces-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brocade/overlays/brocade-communications-systems-operations-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brocade-communications-systems-operations-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brocade/overlays/brocade-communications-systems-session-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brocade-communications-systems-session-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brocade/overlays/brocade-communications-systems-switch-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brocade-communications-systems-switch-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brocade/overlays/brocade-communications-systems-zoning-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/brocade-communications-systems-zoning-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/brocade/capabilities/brocade-capability-edges.yml
  title: Brocade Business Capability Map
  type: CapabilityMap
  url: capabilities/brocade-capability-edges.yml
- group: other
  title: Broadcom
  type: ParentCompany
  url: https://apis.io/providers/broadcom/
- group: agent
  href: https://artifacts.apis.io/brocade/agentic-access/brocade-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brocade-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brocade/security/brocade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brocade-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brocade/authentication/brocade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brocade-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brocade
- group: start
  title: ''
  type: Portal
  url: https://techdocs.broadcom.com/us/en/fibre-channel-networking.html
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.broadcom.com/us/en/fibre-channel-networking.html
- group: start
  title: ''
  type: GettingStarted
  url: https://techdocs.broadcom.com/us/en/fibre-channel-networking/fabric-os/fabric-os-rest-api/9-2-x/v26395730/v24190001.html
- group: operate
  title: ''
  type: Support
  url: https://www.broadcom.com/support/fibre-channel-networking
- group: company
  title: ''
  type: Website
  url: https://www.broadcom.com/products/fibre-channel-networking
- group: start
  title: ''
  type: Signup
  url: https://www.broadcom.com/support/fibre-channel-networking
- group: start
  title: ''
  type: Login
  url: https://www.broadcom.com/support/fibre-channel-networking
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.broadcom.com/company/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.broadcom.com/company/legal/privacy/policy
- group: operate
  title: ''
  type: Community
  url: https://community.broadcom.com/t5/Fibre-Channel-SAN-Forums/bd-p/fibre
- group: company
  title: ''
  type: Blog
  url: https://community.broadcom.com/landingpage/brocade-community
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/brocade
- group: build
  title: ''
  type: SDKs
  url: https://github.com/brocade/pyfos
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.broadcom.com/support/fibre-channel-networking/eol
- group: commercial
  href: https://artifacts.apis.io/brocade/terms/brocade-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brocade-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brocade/eligibility/brocade-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brocade-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/brocade/data-license/brocade-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brocade-data-license.yml
created: '2024-01-01'
description: Brocade, now part of Broadcom, provides Fibre Channel networking solutions for storage area networks (SANs). The Brocade portfolio includes SAN switches, directors, Fabric OS software, and the SANnav management platform, all offering REST APIs for programmable management and automation of SAN infrastructure.
finops:
- has_sources: false
  method: generated
  name: Brocade Finops
  primary_unit: request
  service_category: API
  slug: brocade-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brocade.png
layout: provider
modified: '2026-08-21'
name: Brocade
nav: Providers
network: true
overview: 'Brocade publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Chassis API, Interfaces API, Operations API, and 9 more. Tagged areas include Data Center, Directors, Fibre Channel, Network Automation, and Networking.


  The Brocade catalog on APIs.io includes 1 Spectral governance ruleset.


  Brocade''s developer surface includes authentication, developer portal, documentation, getting-started guide, support, signup flow, engineering blog, and 35 more developer resources.'
plans:
- name: Brocade Plans Pricing
  plan_count: 3
  slug: brocade-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Brocade Rate Limits
  slug: brocade-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Brocade API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: brocade-rules
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.94
  coverage:
    artifact_dirs: 33
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 48.0
    developer_ergonomics: 62.8
    discoverability: 67.9
    operational_transparency: 57.1
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/brocade/brocade-2026-06-20T173715.png
security:
- kind: authentication
  name: Brocade Authentication
  slug: brocade-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Brocade Domain Security
  slug: brocade-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: brocade
tags:
- Data Center
- Directors
- Fibre Channel
- Network Automation
- Networking
- SAN
- Storage Area Networks
- Switches
- Fortune 1000
website: https://www.broadcom.com/products/fibre-channel-networking
---
