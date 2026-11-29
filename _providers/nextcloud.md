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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Nextcloud Agentic Access
  operation_count: 5
  slug: nextcloud-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: Open Collaboration Services REST API for managing shares, users, groups, capabilities, status, notifications, activities, and other Nextcloud server resources. Uses Basic Auth, app passwords, or OAuth
  name: Nextcloud OCS API
  slug: ocs-api
- description: WebDAV interface for files, folders, chunked uploads, trashbin, versions, comments, and search on a Nextcloud server. Provides the primary file-sync protocol used by Nextcloud desktop and mobile clien
  name: Nextcloud WebDAV API
  slug: webdav-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The Autocomplete API from Nextcloud — 1 operation(s) for autocomplete.
  name: Nextcloud Autocomplete API
  phrasing_intents:
  - id: getOcsV2PhpCoreAutocompleteGet
    intent: Autocomplete usernames, groups and emails
    question: Can I autocomplete a user's name as they type in a share field?
  phrasing_ops: 1
  slug: nextcloud-autocomplete-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The Capabilities API from Nextcloud — 1 operation(s) for capabilities.
  name: Nextcloud Capabilities API
  phrasing_intents:
  - id: getOcsV1PhpCloudCapabilities
    intent: Get server and app capabilities
    question: Which server and app capabilities does my Nextcloud instance support?
  phrasing_ops: 1
  slug: nextcloud-capabilities-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The DAV API from Nextcloud — 1 operation(s) for dav.
  name: Nextcloud DAV API
  phrasing_intents:
  - id: postOcsV2PhpAppsDavApiV1Direct
    intent: Generate a direct download link for a file
    question: How do I get a shareable link to download a file directly?
  phrasing_ops: 1
  slug: nextcloud-dav-api
- baseURL: https://your-nextcloud.example/ocs/v2.php
  baseurl_source: declared
  description: The Users API from Nextcloud — 2 operation(s) for users.
  name: Nextcloud Users API
  phrasing_intents:
  - id: getOcsV1PhpCloudUsers
    intent: List all user IDs
    question: How do I get the user IDs of every account on my Nextcloud server?
  - id: getOcsV1PhpCloudUsersByUserId
    intent: Get a user's metadata
    question: How do I look up one user's details by ID?
  phrasing_ops: 2
  slug: nextcloud-users-api
artifact_total: 17
collections:
- collection_type: open
  name: Nextcloud OCS Autocomplete API
  slug: open-nextcloud-autocomplete-api
- collection_type: open
  name: Nextcloud OCS Autocomplete Capabilities API
  slug: open-nextcloud-capabilities-api
- collection_type: open
  name: Nextcloud OCS Autocomplete DAV API
  slug: open-nextcloud-dav-api
- collection_type: open
  name: Nextcloud OCS Autocomplete Users API
  slug: open-nextcloud-users-api
- collection_type: open
  name: Nextcloud OCS API
  slug: open-nextcloud
common:
- group: agent
  href: https://artifacts.apis.io/nextcloud/agentic-access/nextcloud-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nextcloud-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nextcloud/security/nextcloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nextcloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nextcloud/security/nextcloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nextcloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nextcloud/security/nextcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nextcloud-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nextcloud/authentication/nextcloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nextcloud-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nextcloud-gmbh
- group: company
  title: ''
  type: Website
  url: https://nextcloud.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nextcloud.com
- group: docs
  title: ''
  type: Developer Manual
  url: https://docs.nextcloud.com/server/latest/developer_manual/
- group: commercial
  title: ''
  type: Pricing
  url: https://nextcloud.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://nextcloud.com/sign-up/
- group: operate
  title: ''
  type: Support
  url: https://nextcloud.com/support/
- group: company
  title: ''
  type: Blog
  url: https://nextcloud.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nextcloud
- group: build
  title: ''
  type: GitHub Server
  url: https://github.com/nextcloud/server
- group: other
  title: ''
  type: App Store
  url: https://apps.nextcloud.com
- group: other
  href: https://artifacts.apis.io/nextcloud/compliance/nextcloud-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nextcloud-compliance.yml
created: '2026-05-11'
description: Nextcloud is an open-source, self-hosted productivity platform offering file sync and share, collaboration, communication (Talk, Mail, Calendar, Contacts), and office (Nextcloud Office) features as a privacy-focused alternative to public cloud suites. Hosted in private datacenters or on-premises, Nextcloud is widely used by enterprises, governments, and individuals. The Nextcloud APIs include OCS REST APIs, WebDAV for file/folder operations, CalDAV/CardDAV, and an OpenAPI-described developer surface for apps and integrations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nextcloud.png
layout: provider
modified: '2026-05-11'
name: Nextcloud
nav: Providers
network: true
overview: 'Nextcloud publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Autocomplete API, Capabilities API, DAV API, and 3 more. Tagged areas include File Sync, File Sharing, Collaboration, Self-Hosted, and Open Source.


  The Nextcloud catalog on APIs.io includes 1 Spectral governance ruleset.


  Nextcloud''s developer surface includes authentication, documentation, pricing, signup flow, support, engineering blog, and 11 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Nextcloud API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: nextcloud-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 13.6
    contract_quality: 48.0
    developer_ergonomics: 28.6
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 34.2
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
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nextcloud/nextcloud-2026-06-20T190256.png
security:
- kind: authentication
  name: Nextcloud Authentication
  slug: nextcloud-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Nextcloud Domain Security
  slug: nextcloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nextcloud Vulnerability Disclosure
  slug: nextcloud-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Nextcloud Trust Center
  slug: nextcloud-trust-center
  summary_line: ISO 27001, PCI DSS, HIPAA, GDPR
slug: nextcloud
tags:
- File Sync
- File Sharing
- Collaboration
- Self-Hosted
- Open Source
- Productivity
- WebDAV
website: https://nextcloud.com
---
