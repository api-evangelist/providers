---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: MINA Core provides a Java NIO-based API for building high-performance network applications with support for TCP and UDP protocols, an event-driven filter chain for protocol codecs, session management,
  name: Apache MINA Core
  slug: apache-mina-core
- description: Apache MINA SSHD is a comprehensive Java library for client- and server-side SSH protocol implementation. It supports SCP, SFTP, port forwarding, key management, and various authentication methods. Cu
  name: Apache MINA SSHD
  slug: apache-mina-sshd
- description: Apache FtpServer is a 100% pure Java FTP server built on MINA. It is designed to be used as a complete and portable FTP server engine solution based on currently available open protocols. Current vers
  name: Apache FtpServer
  slug: apache-ftpserver
artifact_total: 25
common:
- group: commercial
  href: https://artifacts.apis.io/apache-mina/plans/apache-mina-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-mina-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-mina/rate-limits/apache-mina-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-mina-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-mina/finops/apache-mina-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-mina-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/mina/blob/trunk/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-mina/security/apache-mina-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-mina-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-mina/security/apache-mina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-mina-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://mina.apache.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/mina
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/mina-sshd
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/mina-site
- group: operate
  title: ''
  type: IssueTracker
  url: https://issues.apache.org/jira/browse/DIRMINA
- group: other
  title: ''
  type: MailingList
  url: https://mina.apache.org/mina-project/mailing-lists.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
created: '2026-03-16'
description: Apache MINA is a network application framework that helps develop high-performance and high-scalability network applications. It provides an abstract event-driven asynchronous API over various transports such as TCP/IP and UDP/IP via Java NIO. MINA includes sub-projects for SSH (SSHD), FTP (FtpServer), and XMPP (Vysper) protocols.
features:
- description: Abstract event-driven asynchronous API enabling high-performance non-blocking I/O network application development.
  name: Event-Driven Architecture
- description: Built on Java NIO for scalable, non-blocking network I/O supporting thousands of concurrent connections.
  name: Java NIO Foundation
- description: Pluggable filter chain architecture for protocol codec, logging, compression, and security processing.
  name: Filter Chain
- description: Supports TCP/IP and UDP/IP transports with a unified programming model across both.
  name: Multi-Transport Support
- description: SSHD sub-project provides full SSH client and server implementation with SCP, SFTP, and port forwarding.
  name: SSH Client and Server
- description: FtpServer sub-project provides a complete, embeddable FTP server implementation built on MINA.
  name: FTP Server
- description: Vysper sub-project provides an extensible XMPP server implementation for instant messaging.
  name: XMPP Server
- description: Comprehensive session lifecycle management with configurable timeouts, idle detection, and connection throttling.
  name: Session Management
finops:
- has_sources: false
  method: generated
  name: Apache MINA Finops
  primary_unit: request
  service_category: API
  slug: apache-mina-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-mina.png
integrations:
- description: MINA integrates with the Spring Framework for dependency injection and application lifecycle management.
  name: Spring Framework
- description: Native SLF4J logging integration for structured logging across all MINA components.
  name: SLF4J and Logback
- description: Bouncy Castle cryptography library integration for SSH key management and cryptographic operations in SSHD.
  name: Bouncy Castle
- description: MINA components can be deployed as OSGi bundles in Apache Karaf container.
  name: Apache Karaf
layout: provider
modified: '2026-04-19'
name: Apache MINA
nav: Providers
network: true
overview: 'Apache MINA is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Async I/O, Java, Networking, NIO, and Protocol Framework.


  Apache MINA''s developer surface includes developer portal and 15 more developer resources.'
plans:
- name: Apache MINA Plans Pricing
  plan_count: 3
  slug: apache-mina-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Apache MINA Rate Limits
  slug: apache-mina-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: -0.63
      facet: open_source
      score: 15.0
      weight: 0.1
    base: 21.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 62.5
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 15.0
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-mina/apache-mina-2026-06-20T172122.png
security:
- kind: domain-security
  name: Apache MINA Domain Security
  slug: apache-mina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache MINA Vulnerability Disclosure
  slug: apache-mina-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-mina
tags:
- Async I/O
- Java
- Networking
- NIO
- Protocol Framework
- SSH
use_cases:
- description: Build custom client-server protocols over TCP/UDP using MINA's filter chain and codec framework.
  name: Custom Network Protocol Implementation
- description: Implement SSH automation, SFTP file transfer, and SCP operations using Apache MINA SSHD.
  name: SSH Automation and File Transfer
- description: Embed a fully functional FTP server within Java applications using Apache FtpServer.
  name: Embedded FTP Server
- description: Build network services handling thousands of concurrent connections with minimal resource usage via NIO.
  name: High-Concurrency Network Services
- description: Implement lightweight IoT device communication protocols over TCP/UDP using MINA's framework.
  name: IoT Device Communication
website: https://www.apache.org/
---
